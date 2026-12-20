The HorizontalPodAutoscaler (HPA) compares a metric, such as average CPU use, with the target that you set. Then it changes the replica count in proportion to the difference. The controller repeats this check every 15 seconds by default. Several extra rules slow it down so that it does not add and remove pods too often.

## The basic formula

In each loop, the HPA controller reads the current metric value for the pods of the target Deployment. Then it computes:

```
desiredReplicas = ceil( currentReplicas × currentMetricValue / targetMetricValue )
```

`ceil` rounds up to the next whole number.

For example, a Deployment has 4 pods, and the target is 50% average CPU utilization. If the pods currently average 80%, the result is:

```
ceil( 4 × 80 / 50 ) = ceil( 6.4 ) = 7
```

So the HPA sets the Deployment to 7 pods. If the average later drops to 20%, the result is ceil(7 × 20 / 50) = ceil(2.8) = 3. The HPA then scales down to 3 pods, but only after the scale-down rules below allow it.

The HPA always keeps the result between `minReplicas` and `maxReplicas`.

## Where the metrics come from

- CPU and memory come from the Metrics API. In most clusters, metrics-server provides this API. It collects usage from the kubelet on each node.
- Custom metrics, such as requests per second per pod, come from the Custom Metrics API. An adapter provides that API, for example the Prometheus Adapter or KEDA.
- External metrics, such as the length of a cloud queue, come from the External Metrics API.

CPU utilization is a percentage of the pod's CPU request, so it is relative to what the pod asked for. It is not a percentage of the node's capacity. If a container has no CPU request, the HPA cannot compute utilization for that pod. Then it does not scale on CPU.

## Rules that change the basic result

Tolerance. The HPA does nothing if the ratio of current value to target is between 0.9 and 1.1. With a 50% target, an average of 53% causes no change. This default of 10% stops small changes in load from causing constant scaling.

Several metrics. If you list more than one metric, the HPA computes a desired count for each one. Then it uses the largest count.

Missing metrics and pods that are not ready. Some pods may have no metric yet, or may still be starting. The HPA first computes the result with only the pods that have good data. Then it recomputes with conservative values for the others:

- For a scale-up, it assumes that those pods use 0% of the target.
- For a scale-down, it assumes that they use 100% of the target.

If the recomputed result reverses the direction or falls within the tolerance, the HPA does not scale. It also ignores CPU samples from the first minutes after a pod starts, because CPU use during startup is often much higher than normal.

Stabilization window. For a scale-down, the HPA looks at all the results it computed during the last 300 seconds and uses the highest one. So a short drop in load does not remove pods. The scale-up window is 0 seconds by default, so the HPA scales up at once.

Rate limits. The default policies limit how fast the count changes in one period of 15 seconds:

- Scale up: at most 100% more pods or 4 more pods, whichever is larger.
- Scale down: at most 100% of the current pods. With the 300-second window, this rarely matters.

## Example configuration

This HPA targets 60% CPU and makes scale-down slower than the default:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: api
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: api
  minReplicas: 3
  maxReplicas: 30
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 60
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 600
      policies:
        - type: Pods
          value: 2
          periodSeconds: 60
```

With this `behavior` section, the HPA removes at most 2 pods per minute. It also waits until the load has been low for 10 minutes.

Run `kubectl describe hpa api` to see the current metric values, the desired count, and the events that explain each scaling decision.

## Things to watch

- The HPA uses the average across pods. One overloaded pod among ten idle pods does not cause a scale-up.
- The HPA adds pods, but it does not add nodes. If the cluster has no free capacity, the new pods stay in the Pending state. The Cluster Autoscaler or a tool such as Karpenter must add nodes.
- Set the CPU request close to the real usage of a pod. A request that is too low makes utilization look high, so the HPA scales up too early. A request that is too high has the opposite effect.
- Do not let another tool, such as a deploy pipeline, set `replicas` on the same Deployment. The HPA and the other tool will overwrite each other's value.
- Memory is often a poor scaling metric. Many runtimes, such as the JVM, do not release memory after the load drops, so the HPA may never scale down.
