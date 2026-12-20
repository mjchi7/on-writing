Use `kubectl rollout undo`. This command returns a Deployment to its previous revision.

1. Check the revision history of the Deployment:

   ```
   kubectl rollout history deployment/<name> -n <namespace>
   ```

2. Roll back to the previous revision:

   ```
   kubectl rollout undo deployment/<name> -n <namespace>
   ```

   To roll back to a specific revision, add `--to-revision`:

   ```
   kubectl rollout undo deployment/<name> -n <namespace> --to-revision=3
   ```

3. Watch the rollback until it finishes:

   ```
   kubectl rollout status deployment/<name> -n <namespace>
   ```

4. Confirm that the pods run the old image:

   ```
   kubectl get pods -n <namespace>
   kubectl describe deployment/<name> -n <namespace>
   ```

Some limits apply:

- Kubernetes keeps 10 old revisions by default. The `revisionHistoryLimit` field in the Deployment controls this number. If the old revision is gone, you cannot roll back to it with this command.
- A rollback changes only the Deployment. It does not undo changes to ConfigMaps, Secrets, or database schemas. You must revert those yourself.
- If you deploy with Helm, use `helm rollback <release> <revision>` instead. Helm then rolls back all the resources in the release.
- If you deploy with a GitOps tool such as Argo CD or Flux, revert the commit in Git. Otherwise, the tool will deploy the bad version again on its next sync.
