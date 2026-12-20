The quickest way to roll back a bad Deployment is `kubectl rollout undo`. Here's the full process.

### 1. Check the rollout history

```bash
kubectl rollout history deployment/<name> -n <namespace>
```

This lists the revisions Kubernetes has kept. To see what a specific revision contained:

```bash
kubectl rollout history deployment/<name> -n <namespace> --revision=3
```

### 2. Roll back

To go back to the previous revision:

```bash
kubectl rollout undo deployment/<name> -n <namespace>
```

To go back to a specific revision:

```bash
kubectl rollout undo deployment/<name> -n <namespace> --to-revision=3
```

### 3. Watch the rollback finish

```bash
kubectl rollout status deployment/<name> -n <namespace>
```

Then confirm the pods are healthy:

```bash
kubectl get pods -n <namespace> -l app=<label>
```

### If a rollout is still in progress

If the bad version is still rolling out, you can pause it first to stop more pods from being replaced:

```bash
kubectl rollout pause deployment/<name> -n <namespace>
```

Run `kubectl rollout resume` once you've fixed or undone the change. (Note that `rollout undo` does not work on a paused Deployment, so resume it before undoing.)

### Things to keep in mind

- **Keep your source of truth in sync.** `rollout undo` changes the live cluster only. If you deploy with Helm, Argo CD, Flux, or manifests in Git, the next sync may reapply the bad version. In that case, roll back through that tool instead: for example, `helm rollback <release> <revision>`, or revert the commit in Git and let Argo CD or Flux apply it.
- **History is limited.** Kubernetes keeps 10 old ReplicaSets by default (`revisionHistoryLimit`). If you set it lower, older revisions may not be available.
- **Only the pod template is rolled back.** ConfigMaps, Secrets, and database migrations are not reverted. If the bad deploy changed any of those, you have to revert them separately.
- **Record why.** Add a change-cause annotation so the history is readable later:
  ```bash
  kubectl annotate deployment/<name> kubernetes.io/change-cause="Rollback: v1.4.2 caused 500s"
  ```
