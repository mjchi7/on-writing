The HorizontalPodAutoscaler (HPA) runs a control loop, by default every 15 seconds, that compares observed metrics against your targets and computes a desired replica count.

## The core formula

For each metric, the HPA calculates:

```
desiredReplicas = ceil(currentReplicas × (currentMetricValue / desiredMetricValue))
```

For example, if you have 4 pods averaging 90% CPU and your target is 60%:

```
ceil(4 × 90 / 60) = ceil(6) = 6 pods
```

If you configure multiple metrics (say CPU and requests per second), the HPA computes a desired count for each and picks the **highest**.

## Where the metrics come from

- **Resource metrics** (CPU, memory) come from the Metrics Server via the `metrics.k8s.io` API. Utilization is measured as a percentage of the pod's **resource requests**, so if your pods don't set requests, CPU-based scaling won't work.
- **Custom metrics** (e.g., queue depth per pod) come from an adapter like Prometheus Adapter via `custom.metrics.k8s.io`.
- **External metrics** (e.g., an SQS queue length) come via `external.metrics.k8s.io`.

## Details that affect the decision

- **Tolerance:** If the ratio of current to target is within 10% of 1.0 (configurable cluster-wide), the HPA does nothing. This prevents constant small adjustments.
- **Not-ready and missing pods:** Pods that are still starting up or have no metrics yet are handled conservatively. When scaling up, missing pods are assumed to be at 0% usage; when scaling down, they're assumed to be at 100%. This dampens the decision in both directions.
- **Min/max bounds:** The result is always clamped to `minReplicas` and `maxReplicas`.
- **Stabilization window:** For scale-down, the HPA looks at all recommendations over the last 5 minutes (default) and uses the highest one. This prevents flapping when load briefly dips. Scale-up has no stabilization window by default, so it reacts quickly.
- **Scaling policies:** With `autoscaling/v2`, the `behavior` field lets you limit the rate of change, e.g., "add at most 4 pods or 100% per 15 seconds," or "remove at most 10% per minute."

## Example spec

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: web
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: web
  minReplicas: 2
  maxReplicas: 20
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 60
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
```

## Summary

Every 15 seconds, the HPA reads metrics, computes `current × (actual / target)` for each metric, takes the maximum, skips the change if it's within tolerance, applies stabilization and rate limits, clamps to min/max, and then updates the Deployment's replica count. The Deployment controller and scheduler handle actually creating the pods. If new pods can't be scheduled because the cluster is full, you'd need the Cluster Autoscaler (or Karpenter) to add nodes.
