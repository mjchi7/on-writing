You can roll back a Deployment to its previous version with `kubectl rollout undo`. Kubernetes keeps a history of the ReplicaSets that each Deployment creates, so it can return to an earlier version of the pod template.

1. Check the rollout history of the Deployment:

   ```bash
   kubectl rollout history deployment/my-app -n my-namespace
   ```

   Each line shows a revision number. If you want to see the details of one revision, add `--revision=<number>`.

2. Roll back to the previous revision:

   ```bash
   kubectl rollout undo deployment/my-app -n my-namespace
   ```

   If you want a specific older revision, add `--to-revision=<number>`:

   ```bash
   kubectl rollout undo deployment/my-app -n my-namespace --to-revision=3
   ```

3. Watch the rollback until it finishes:

   ```bash
   kubectl rollout status deployment/my-app -n my-namespace
   ```

4. Confirm that the pods run the old image:

   ```bash
   kubectl get pods -n my-namespace
   kubectl describe deployment my-app -n my-namespace | grep Image
   ```

Keep these points in mind:

- `rollout undo` restores only the pod template. It does not restore ConfigMaps, Secrets, or database changes. If the bad deployment changed any of these, you must revert them separately.
- If you deploy with GitOps tools such as Argo CD or Flux, revert the commit in Git instead. Otherwise, the tool will apply the bad version again at its next sync.
- If you deploy with Helm, use `helm history <release>` and `helm rollback <release> <revision>`. Helm then also restores the other resources in the chart.
- Kubernetes keeps 10 old revisions by default. You can change this number with the `revisionHistoryLimit` field of the Deployment.
- To stop a rollout that is still in progress before you decide what to do, run `kubectl rollout pause deployment/my-app`.
