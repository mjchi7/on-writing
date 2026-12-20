A consumer group rebalance is the process in which Kafka reassigns the partitions of a topic among the consumers in a group. During a rebalance, some or all consumers stop reading messages. Messages keep arriving in the partitions, so they wait longer before a consumer processes them. That extra wait shows up as a latency spike.

## How a consumer group works

A consumer group is a set of consumers that share the work of reading a topic. Kafka gives each partition to exactly one consumer in the group. For example, if a topic has 6 partitions and the group has 3 consumers, each consumer usually reads 2 partitions.

One broker acts as the group coordinator for each group. The coordinator tracks which consumers are alive. It also decides when the group must change its partition assignment.

## What triggers a rebalance

The coordinator starts a rebalance when the set of consumers or partitions changes. Common causes:

- A new consumer joins the group, for example when you scale up a deployment.
- A consumer leaves the group cleanly, for example during a rolling restart.
- A consumer stops sending heartbeats for longer than `session.timeout.ms`. The coordinator then treats it as dead.
- A consumer takes longer than `max.poll.interval.ms` between two calls to `poll()`. The consumer then leaves the group, even though its process still runs.
- Someone adds partitions to a subscribed topic, or a new topic matches a subscription pattern.

## What happens during a rebalance

With the classic "eager" protocol, the steps are:

1. The coordinator tells every consumer that a rebalance has started.
2. Each consumer commits its offsets and gives up all of its partitions.
3. Each consumer sends a JoinGroup request to the coordinator.
4. The coordinator picks one consumer as the leader. The leader computes the new assignment.
5. The coordinator sends each consumer its new partitions in a SyncGroup response.
6. Each consumer fetches the last committed offset for its new partitions and starts to read again.

Between step 2 and step 6, no consumer in the group reads any partition. Kafka users often call this pause "stop the world".

## Why the rebalance causes latency spikes

The group stops consuming for the whole rebalance. The coordinator must wait for every member to send JoinGroup, or for the timeout to expire. So one slow consumer delays the whole group.

Here is a worked example. Suppose producers write 2,000 messages per second, and a rebalance takes 8 seconds. During those 8 seconds, about 16,000 messages build up. After the rebalance ends, the consumers must process this backlog on top of the new traffic. The oldest of these messages waited at least 8 seconds, so end-to-end latency for them rises from milliseconds to seconds.

Several other effects add to the delay:

- A consumer that gets a new partition often starts with empty local state. For example, a Kafka Streams app may need to restore a state store from its changelog topic before it can process records.
- If a consumer did not commit its offsets before it lost a partition, the next owner reads those messages again. This adds duplicate work.
- When a consumer crashes, the coordinator waits for the full `session.timeout.ms` before it notices. With a 45-second timeout, the partitions of the dead consumer get no reads for at least 45 seconds.
- Rebalances can repeat. For example, if processing a batch takes longer than `max.poll.interval.ms`, the consumer leaves the group, rejoins, and triggers a new rebalance. Each rebalance makes the backlog bigger, so the next batch takes even longer.

## How to reduce the impact

- Use the cooperative sticky assignor (`partition.assignment.strategy=CooperativeStickyAssignor`). With this setting, consumers give up only the partitions that move. The other partitions keep being read during the rebalance.
- On Kafka 4.0 and later, consider the new consumer group protocol (KIP-848, `group.protocol=consumer`). The broker computes assignments, and each consumer changes its partitions without a group-wide pause.
- Use static membership by setting `group.instance.id` on each consumer. Then a consumer that restarts within `session.timeout.ms` gets its old partitions back, and the restart does not trigger a rebalance.
- Keep the processing time for one `poll()` batch well under `max.poll.interval.ms`. You can lower `max.poll.records`, or move slow work out of the poll loop.
- Do rolling deploys slowly enough that the group finishes one rebalance before the next consumer restarts.

Watch the consumer lag metric for the group. A rebalance appears as a jump in lag across many partitions at the same time.
