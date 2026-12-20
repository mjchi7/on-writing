For a Deployment, use `kubectl rollout undo`. Kubernetes keeps a history of the ReplicaSets that each Deployment created, so it can switch back to an earlier version.

## Steps

1. Check the rollout history of the Deployment:

   ```bash
   kubectl rollout history deployment/my-app -n my-namespace
   ```

   Each line shows a revision number. The highest number is the current version.

2. Look at a specific revision if you need to confirm which image or config it used:

   ```bash
   kubectl rollout history deployment/my-app -n my-namespace --revision=3
   ```

3. Roll back to the previous revision:

   ```bash
   kubectl rollout undo deployment/my-app -n my-namespace
   ```

   To go back to a specific revision instead, add `--to-revision`:

   ```bash
   kubectl rollout undo deployment/my-app -n my-namespace --to-revision=3
   ```

4. Watch the rollback until it finishes:

   ```bash
   kubectl rollout status deployment/my-app -n my-namespace
   ```

5. Confirm that the pods run the expected image:

   ```bash
   kubectl get deployment my-app -n my-namespace -o jsonpath='{.spec.template.spec.containers[*].image}'
   ```

## If the bad rollout is still in progress

If the new pods are still starting, you can pause the rollout first so that Kubernetes does not replace more old pods:

```bash
kubectl rollout pause deployment/my-app -n my-namespace
```

You must resume the Deployment before `rollout undo` can take effect:

```bash
kubectl rollout resume deployment/my-app -n my-namespace
kubectl rollout undo deployment/my-app -n my-namespace
```

## Watch out for

- `rollout undo` restores only the pod template of the Deployment. It does not restore ConfigMaps, Secrets, database migrations, or other resources. If the bad deployment changed a ConfigMap, you must revert that change separately. Then restart the pods with `kubectl rollout restart`.
- Kubernetes keeps only the number of old revisions that `spec.revisionHistoryLimit` allows. The default is 10. If you set it to 0, you cannot roll back.
- If you deploy with Helm, use `helm rollback <release> <revision>` instead. Helm tracks all the resources in the release, so it reverts ConfigMaps and other objects too. Find the revision with `helm history <release>`.
- If you use GitOps tools such as Argo CD or Flux, revert the commit in Git. Otherwise, the tool will sync the cluster back to the bad version.
- After the rollback, your manifests or Git repository still describe the bad version. Update them, so that the next deploy does not bring the bad version back.
