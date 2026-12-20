The HorizontalPodAutoscaler (HPA) compares a measured metric with a target value that you set. When the measured value is higher than the target, the HPA increases the number of pods in proportion to the gap. It repeats this check every 15 seconds by default.

## The formula

On each check, the HPA controller calculates the desired number of replicas with this formula:

```
desiredReplicas = ceil( currentReplicas × currentMetricValue / targetMetricValue )
```

Here is an example with CPU. Your Deployment runs 4 pods, and the HPA target is 50% average CPU utilization. The pods currently average 80% CPU.

```
desiredReplicas = ceil( 4 × 80 / 50 ) = ceil( 6.4 ) = 7
```

The HPA then sets the Deployment's replica count to 7. If the average later drops to 20%, the formula gives `ceil(7 × 20 / 50) = ceil(2.8) = 3`, so the HPA reduces the count to 3.

## Where the numbers come from

For CPU and memory, the HPA reads pod usage from the Metrics API. In most clusters, the metrics-server component provides this API. The HPA calculates CPU utilization as a percentage of the pod's CPU **request**, which is the amount that you set in `resources.requests.cpu`. As a result, the HPA can't scale on CPU utilization if your containers don't set a CPU request.

You can also scale on custom metrics, such as requests per second, or on external metrics, such as the length of a queue. For these metrics, you need an adapter, for example the Prometheus Adapter or KEDA, that exposes the values through the Kubernetes metrics APIs.

## Rules that change the raw result

The formula alone would make the HPA change the pod count too often. So the controller applies several extra rules:

- **Tolerance.** The HPA ignores the result when the ratio of current value to target is within 10% of 1.0. In the example above, an average of 53% CPU gives a ratio of 1.06, so nothing changes.
- **Minimum and maximum.** The result always stays between `minReplicas` and `maxReplicas`.
- **Several metrics.** If you configure more than one metric, the HPA calculates a replica count for each metric. Then it uses the highest count.
- **Scale-down stabilization.** By default, the HPA looks at all the results from the last 300 seconds before it removes pods. It uses the highest of those results. This prevents a short dip in load from removing pods that you will need again a minute later.
- **Scale-up speed.** By default, the HPA adds pods without a waiting window. In one step, it can add 4 pods or double the current count, whichever is larger.
- **Pods that are not ready.** When the HPA wants to scale up, it treats pods that are starting or not ready as if they use 0% of the target. When it wants to scale down, it treats pods with missing metrics as if they use 100% of the target. Both assumptions make the HPA change the count less.

You can change the stabilization windows and the scale rates in the `behavior` section of the HPA spec. For example, this setting allows scale-down by at most 1 pod per minute:

```yaml
behavior:
  scaleDown:
    stabilizationWindowSeconds: 300
    policies:
      - type: Pods
        value: 1
        periodSeconds: 60
```

## Things to watch out for

- The HPA reacts to load that already exists. New pods need time to start, pass their readiness probe, and warm up. During that time, the existing pods carry the extra load. If your traffic rises very fast, set a lower target or a higher `minReplicas`.
- Memory is often a poor metric for scaling. Many applications don't release memory after load drops, so the HPA may never scale the pods back down.
- If you set CPU requests much lower than real usage, the utilization percentage looks very high. Then the HPA scales up more than you expect.
- The HPA only changes the pod count. If the cluster has no free capacity for the new pods, they stay in the `Pending` state. You need the Cluster Autoscaler or a similar tool to add nodes.
