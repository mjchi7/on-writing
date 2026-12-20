The HorizontalPodAutoscaler (HPA) compares a current metric with a target value that you set. When the metric is above the target, the HPA raises the number of replicas in the Deployment or StatefulSet that it controls.

## The basic formula

The HPA controller runs a check every 15 seconds by default. You can change this interval with the `--horizontal-pod-autoscaler-sync-period` flag on the kube-controller-manager. In each check, the controller computes the desired number of replicas with this formula:

```
desiredReplicas = ceil( currentReplicas × currentMetricValue / targetMetricValue )
```

For example, suppose you set a target CPU use of 50% and you have 4 pods. If the pods use 80% CPU on average, the controller computes `ceil(4 × 80 / 50) = ceil(6.4) = 7`. So the HPA scales the Deployment to 7 pods.

## Where the metric values come from

The HPA reads metrics from three APIs:

- The resource metrics API (`metrics.k8s.io`) gives CPU and memory use. The metrics-server component usually provides this API.
- The custom metrics API (`custom.metrics.k8s.io`) gives metrics about Kubernetes objects, such as requests per second for each pod. An adapter such as the Prometheus Adapter usually provides it.
- The external metrics API (`external.metrics.k8s.io`) gives metrics from outside the cluster, such as the length of a cloud message queue.

For CPU and memory, the HPA measures use as a percentage of the pod's resource **request**. If a container has no CPU request, the HPA cannot compute a CPU percentage for that pod. As a result, CPU-based scaling does not work for it.

## Rules that change the result

The controller does not apply the formula blindly. Several rules adjust the result:

- **Tolerance.** If the ratio of current value to target value is within 10% of 1.0, the controller makes no change. This rule stops small changes in load from causing constant scaling.
- **Pods that are not ready.** The controller leaves out pods that are still starting or that have no metrics yet. When it scales up, it assumes these pods use 0% of the target. When it scales down, it assumes they use 100%. This makes the controller more careful in both directions.
- **More than one metric.** If you list several metrics, the controller computes a replica count for each one. Then it uses the highest count.
- **Limits.** The result always stays between `minReplicas` and `maxReplicas`.

## How fast it scales

The `behavior` field in the `autoscaling/v2` API controls how fast the HPA can change the replica count.

By default, the HPA scales up at once when the formula asks for more pods. Scale-down is slower. The controller uses a stabilization window of 300 seconds for scale-down. It looks at all the replica counts it computed in the last 5 minutes and picks the highest one. So the HPA removes pods only after the load stays low for 5 minutes.

You can also set policies such as "add at most 4 pods every 60 seconds" or "remove at most 10% of pods every minute".

## A short example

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
  minReplicas: 2
  maxReplicas: 20
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 60
```

With this configuration, the HPA keeps average CPU use near 60% of the CPU request. It never runs fewer than 2 pods or more than 20 pods.

New pods need time to start and pass their readiness probe. During that time, the existing pods carry the extra load. If your traffic rises very fast, set a lower target or a higher `minReplicas` value so that you have spare capacity.
