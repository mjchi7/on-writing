A **consumer group rebalance** is the process Kafka uses to redistribute topic partitions among the consumers in a group whenever group membership or the subscription changes.

## The basics

In a consumer group, each partition is assigned to exactly one consumer at a time. That's how Kafka parallelizes consumption while preserving per-partition ordering. When something changes, the group has to agree on a new assignment. Common triggers:

- A consumer joins the group (scaling up, a pod restart, a deploy).
- A consumer leaves cleanly (shutdown) or is presumed dead (missed heartbeats past `session.timeout.ms`).
- A consumer takes too long between `poll()` calls and exceeds `max.poll.interval.ms`, so the coordinator kicks it out.
- The set of partitions changes (new partitions added, or a regex subscription matches a new topic).

The group coordinator (a broker) orchestrates this. One consumer, the group leader, computes the new assignment using the configured assignor, and the coordinator distributes it.

## Why it causes latency spikes

### 1. Stop-the-world pauses (eager rebalancing)

With the classic **eager** protocol (used by `RangeAssignor`, `RoundRobinAssignor`, and the default `StickyAssignor` in older clients), every consumer must:

1. Revoke **all** of its partitions.
2. Commit offsets for them.
3. Rejoin the group (`JoinGroup`).
4. Wait for everyone else to rejoin.
5. Receive the new assignment (`SyncGroup`).

During this window, **no one in the group consumes anything**, even consumers whose partitions end up unchanged. The pause lasts as long as the slowest member takes to rejoin, so one sluggish consumer stalls the whole group.

### 2. Waiting on slow members

The coordinator waits for all known members to rejoin, up to the rebalance timeout (which is tied to `max.poll.interval.ms`). If a consumer is in the middle of processing a big batch, it won't notice the rebalance until its next `poll()`. With a large `max.poll.interval.ms` (say, 5 minutes) and slow processing, the group can sit idle for a long time.

### 3. Cascading or repeated rebalances

Rebalances can trigger more rebalances:

- During a rolling deploy, each pod restart causes a leave and a join, so you get a sequence of rebalances back to back.
- If processing is slow because of the rebalance itself (for example, caches are cold after reassignment), consumers may exceed `max.poll.interval.ms`, get evicted, and trigger another round.
- Long GC pauses can cause missed heartbeats and spurious evictions.

### 4. Post-rebalance warm-up

After a consumer receives new partitions, it has to:

- Fetch committed offsets for them.
- Possibly rebuild local state (common in Kafka Streams, where a state store may need restoring from a changelog topic, which can take minutes).
- Warm up caches and connections.

So even after the rebalance "finishes," throughput stays depressed for a while.

### 5. Duplicate processing

If offsets weren't committed before partitions were revoked, the new owner reprocesses messages from the last committed offset. That adds extra work right when the system is already catching up, and it increases end-to-end lag.

## The visible result

Consumer lag builds up for every partition during the pause, then drains once consumption resumes. Downstream, this looks like a latency spike: messages produced during the rebalance window arrive late, sometimes by seconds, sometimes by minutes.

## How to reduce the impact

- **Use cooperative rebalancing.** `CooperativeStickyAssignor` (Kafka 2.4+) moves only the partitions that actually need to move. Consumers keep processing their unaffected partitions during the rebalance.
- **Use the new consumer group protocol** (KIP-848, `group.protocol=consumer`, GA in Kafka 4.0). It moves assignment logic to the broker and makes rebalances incremental and far less disruptive.
- **Use static group membership.** Set `group.instance.id` so a consumer that restarts within `session.timeout.ms` reclaims its old partitions without triggering a rebalance. This helps a lot with rolling deploys.
- **Tune timeouts.** Keep `max.poll.records` small enough that each poll loop finishes well within `max.poll.interval.ms`. Set `session.timeout.ms` and `heartbeat.interval.ms` so that brief hiccups don't cause evictions, but real failures are still detected reasonably fast.
- **Keep the poll loop fast.** Move heavy work to a separate thread pool if needed, but be careful about offset commits and ordering when you do.
- **Commit offsets in the revocation callback** (`onPartitionsRevoked`) to minimize duplicate processing.
- **For Kafka Streams**, use standby replicas (`num.standby.replicas`) so state doesn't need a full restore after reassignment.

In short, a rebalance is Kafka's way of keeping partition ownership consistent, but with older protocols it pauses consumption across the group, and the after-effects (state restoration, reprocessing, cascading rebalances) can stretch that pause into a noticeable latency spike.
