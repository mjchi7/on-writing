A consumer group rebalance is the process in which Kafka reassigns the partitions of a topic among the consumers in a group. During a rebalance, some or all consumers stop reading messages. As a result, messages wait in the partitions, and the end-to-end delay rises until the rebalance finishes.

## How a consumer group works

A consumer group is a set of consumers that share the work of reading a topic. Kafka gives each partition to exactly one consumer in the group. For example, a topic with 6 partitions and a group with 3 consumers gives each consumer 2 partitions.

One broker acts as the group coordinator. The coordinator tracks which consumers are in the group. Each consumer sends heartbeats to the coordinator to show that it is still alive.

## What starts a rebalance

The coordinator starts a rebalance when the membership of the group or the set of partitions changes. These events cause a rebalance:

- A new consumer joins the group, for example during a deploy or a scale-up.
- A consumer leaves the group because it shut down.
- A consumer stops sending heartbeats for longer than `session.timeout.ms`. The coordinator then treats the consumer as dead.
- A consumer does not call `poll()` again within `max.poll.interval.ms`. This happens when the consumer takes too long to process one batch of records. The coordinator then removes the consumer from the group.
- Someone adds partitions to the topic.
- The subscription changes, for example when a consumer subscribes with a regex pattern and a new matching topic appears.

## Why a rebalance causes latency spikes

The classic protocol is called the "eager" protocol. Under the eager protocol, a rebalance has these steps:

1. Every consumer in the group gives up all of its partitions.
2. Every consumer commits its offsets and sends a request to rejoin the group.
3. The coordinator waits until all members rejoin, or until a timeout passes.
4. One consumer, the group leader, computes a new assignment of partitions.
5. The coordinator sends the new assignment to each consumer.
6. Each consumer starts to read its new partitions from the last committed offset.

No consumer in the group reads any message from step 1 to step 6. This pause is often called a "stop-the-world" pause. Producers keep writing during the pause, so the consumer lag grows. When reading starts again, the consumers must work through the backlog. The delay for each message therefore stays high for some time after the rebalance ends.

Several other effects make the pause longer or the spike larger:

- A slow consumer delays the whole group. The coordinator waits for every member to rejoin, so one consumer that is busy with a long batch holds up all the others.
- Consumers often lose local state. If a consumer kept a cache or an in-memory aggregate for a partition, it must rebuild that state when it gets a new partition. Kafka Streams applications may need to restore a state store from a changelog topic. This restore can take minutes.
- Consumers may process some messages twice. A consumer can process records and then lose its partition before it commits the offsets. The next owner of the partition then reads those records again.
- Rebalances can repeat. During a rolling deploy, each consumer that restarts leaves and rejoins. Each restart can trigger a new rebalance. A consumer that often exceeds `max.poll.interval.ms` also triggers rebalance after rebalance.

## How to reduce the impact

- Use the cooperative sticky assignor (`CooperativeStickyAssignor`). With this assignor, consumers give up only the partitions that must move to another consumer. The other consumers keep reading their partitions during the rebalance.
- Use static group membership. Set `group.instance.id` to a stable value for each consumer. A consumer that restarts within `session.timeout.ms` then gets its old partitions back without a rebalance. This helps a lot during rolling deploys.
- Keep the processing time of each batch well below `max.poll.interval.ms`. You can lower `max.poll.records` or raise `max.poll.interval.ms`.
- Tune `session.timeout.ms` and `heartbeat.interval.ms`. A short session timeout finds dead consumers faster but causes more false rebalances on short network delays.
- On Kafka 3.7 and later, consider the new consumer group protocol from KIP-848 (`group.protocol=consumer`). With this protocol, the broker computes the assignment and updates each consumer separately. As a result, consumers do not need to stop all together.
