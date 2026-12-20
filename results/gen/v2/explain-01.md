A consumer group rebalance is the process in which Kafka reassigns the partitions of a topic among the consumers in a group. During a rebalance, some or all consumers stop reading messages, so messages wait in the partitions and end-to-end latency rises.

## What a consumer group is

A consumer group is a set of consumers that share the work of reading one or more topics. Kafka assigns each partition to exactly one consumer in the group. For example, if a topic has 6 partitions and the group has 3 consumers, each consumer usually reads 2 partitions.

## When a rebalance happens

Kafka starts a rebalance when the set of consumers or partitions changes. The common triggers are:

- A new consumer joins the group, for example during a scale-up or a deploy.
- A consumer leaves the group cleanly, for example when it shuts down.
- A consumer stops sending heartbeats for longer than `session.timeout.ms`, so the group coordinator marks it as dead.
- A consumer takes longer than `max.poll.interval.ms` between two calls to `poll()`, so the coordinator removes it from the group.
- An admin adds partitions to a subscribed topic, or a new topic matches a subscription pattern.

The group coordinator is the broker that manages the group. It tells the consumers to rejoin, and then one consumer (the group leader) computes the new assignment.

## Why a rebalance causes latency spikes

With the older "eager" rebalance protocol, every consumer gives up all of its partitions at the start of the rebalance. No consumer reads any message until the group agrees on the new assignment. This pause usually lasts from a few hundred milliseconds to several seconds. In large groups or with slow consumers, it can last much longer. Producers keep writing during the pause, so a backlog builds up and latency rises for every partition.

Several other effects add to the delay:

- Each consumer must commit its offsets before it gives up a partition. If a consumer does not commit in time, the new owner starts from the last committed offset and processes some messages a second time.
- A consumer that gets a new partition often has cold state. For example, a Kafka Streams app may need to rebuild a local state store from a changelog topic before it can process new messages.
- The coordinator waits for slow consumers to rejoin. One slow consumer delays the whole group.
- Rebalances can repeat. If a consumer is too slow to call `poll()` in time, the coordinator removes it. The consumer then rejoins and starts another rebalance. This loop can keep the group unstable for minutes.

## How to reduce the impact

- Use the cooperative sticky assignor (`CooperativeStickyAssignor`). With this protocol, consumers keep the partitions that do not move, and only the moved partitions pause.
- Use static group membership by setting `group.instance.id`. Then a consumer that restarts within the session timeout gets its old partitions back, and Kafka does not start a rebalance.
- Set `max.poll.interval.ms` above the longest time that your code needs to process one batch. You can also lower `max.poll.records` so that each batch finishes faster.
- Roll out deploys one consumer at a time, so that each change causes a small rebalance.
- In Kafka 4.0 and later, you can use the new consumer rebalance protocol (KIP-848). With this protocol, the broker computes the assignment and moves partitions one at a time, so most consumers keep reading during the change.
