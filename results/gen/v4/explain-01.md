A consumer group rebalance is the process in which Kafka reassigns the partitions of a topic among the consumers in a group. During a rebalance, some or all consumers stop reading messages. New messages keep arriving while no consumer reads them, so the delay of those messages grows until the rebalance ends.

## The terms you need

A Kafka topic is split into partitions. Each partition is an ordered log of messages, stored on the brokers, which are the Kafka servers.

A consumer group is a set of consumer processes that share the work of reading one or more topics. All of them use the same `group.id` setting. Kafka gives each partition to exactly one consumer in the group. For example, a topic with 6 partitions and a group with 3 consumers gives 2 partitions to each consumer.

For each group, one broker acts as the group coordinator. The coordinator tracks which consumers belong to the group. Each consumer sends a heartbeat to the coordinator every few seconds. A heartbeat is a small request that tells the coordinator that the consumer process is still running.

An offset is the position of a message in a partition. Each consumer commits (saves) the offset of the next message it will read, so that another consumer can continue from that point later.

## What starts a rebalance

The group must change the partition assignment whenever the set of members or the set of partitions changes. Common triggers are:

- A new consumer joins the group, for example when you add instances or a pod restarts.
- A consumer shuts down cleanly and sends a "leave group" request.
- A consumer stops sending heartbeats for longer than `session.timeout.ms`, which is 45 seconds by default since Kafka 3.0. The coordinator then removes it from the group.
- A consumer does not call `poll()` within `max.poll.interval.ms`, which is 5 minutes by default. This happens when the processing of one batch takes too long. The consumer then leaves the group.
- Someone adds partitions to a subscribed topic, or a new topic matches a subscription pattern.

## What happens during a rebalance

The Java client uses an "eager" assignor by default unless you change `partition.assignment.strategy`. With the classic protocol and an eager assignor, the steps are:

1. The coordinator tells every member that a rebalance has started.
2. Every consumer stops reading, commits its offsets, and gives up all its partitions.
3. Every consumer sends a JoinGroup request. The coordinator waits until all members have joined or until a timeout passes.
4. One consumer, the group leader, computes a new assignment. The coordinator sends the assignment to all members in the SyncGroup step.
5. Each consumer fetches the committed offset for each of its new partitions and starts reading again.

Between step 2 and step 5, no consumer in the group reads any partition.

## Why this causes latency spikes

Several effects add delay, and they often occur together.

All processing pauses. With the eager protocol, the whole group stops, even for partitions that will go back to the same consumer. A rebalance that takes 5 seconds adds up to 5 seconds of delay to every message that arrives during it.

Failure detection takes time. If a consumer crashes and does not send a "leave group" request, the coordinator waits up to `session.timeout.ms` before it starts the rebalance. With the 45-second default, no one reads the partitions of the crashed consumer for up to 45 seconds, plus the time of the rebalance itself.

A slow member delays the whole group. In step 3, the coordinator waits for every member to rejoin. A consumer that is busy with a long batch rejoins only at its next `poll()` call, and all other members wait until then.

Consumers process some messages again. The new owner of a partition starts from the last committed offset. If the old owner processed messages but did not commit their offsets, the new owner processes those messages a second time. This extra work adds load at the moment when the group restarts.

Caches and local state start empty. A consumer that gets a new partition may have no cached data for the keys in that partition, so its first lookups go to the database. Kafka Streams applications may also need to restore a state store from its changelog topic before they can process new messages. For large state, a restore can take minutes.

Rebalances can repeat. A rolling deploy of 10 consumers can cause up to 20 rebalances, because each restart causes one rebalance when the pod leaves and one more when it rejoins.

For example, take a group of 4 consumers that reads a topic with 12 partitions at 2,000 messages per second in total. One consumer crashes. The coordinator waits 45 seconds before it starts the rebalance, and the rebalance takes 3 seconds. During the 45 seconds, the 3 partitions of the crashed consumer collect about 22,500 unread messages (500 per second × 45 seconds). During the 3-second rebalance, all 12 partitions collect about 6,000 more. The consumer lag, which is the number of unread messages, rises sharply. The end-to-end delay stays high until the consumers read through the backlog.

## How to reduce the impact

- Use the cooperative sticky assignor by setting `partition.assignment.strategy` to `org.apache.kafka.clients.consumer.CooperativeStickyAssignor`. With this assignor, each consumer keeps the partitions that do not move and keeps reading them during the rebalance. Only the partitions that move to another consumer pause.
- Use static membership. Set `group.instance.id` to a stable value for each consumer, such as the pod name. A consumer that restarts within `session.timeout.ms` then gets its old partitions back, and no rebalance happens. This helps most during rolling deploys.
- On Kafka 4.0 or later, consider the new consumer group protocol from KIP-848 (`group.protocol=consumer`). With this protocol, the broker computes the assignment. Each consumer gives up or takes only the partitions that move, so the other partitions stay in use.
- Keep the processing time of each `poll()` batch well under `max.poll.interval.ms`. If a batch takes too long, lower `max.poll.records` or move the slow work to a separate thread.
- Commit offsets in `ConsumerRebalanceListener.onPartitionsRevoked`. Kafka calls this method just before a consumer gives up partitions, so the new owner processes fewer messages twice.
- Lower `session.timeout.ms` if you need faster failure detection. The cost is that a short stall can then remove a healthy consumer and cause an extra rebalance. A common cause of such a stall is a garbage-collection pause, in which the Java runtime stops the program to free memory.
