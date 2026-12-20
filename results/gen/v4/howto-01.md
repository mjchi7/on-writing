Use `kubectl rollout undo`. It returns a Deployment to its previous revision. A revision is a saved copy of the Deployment's pod template, which is the part of the spec that describes the containers, images, environment variables, and so on. Kubernetes saves a new revision each time the pod template changes.

## Steps

1. Check the state of the current rollout.

   ```bash
   kubectl rollout status deployment/my-app -n my-namespace
   ```

   If the rollout is still running and you want to stop it before more pods change, pause it first:

   ```bash
   kubectl rollout pause deployment/my-app -n my-namespace
   ```

   A paused Deployment does not change any more pods until you resume it. Run `kubectl rollout resume` before the undo in step 3, because Kubernetes refuses to roll back a paused Deployment.

2. List the saved revisions and find the last good one.

   ```bash
   kubectl rollout history deployment/my-app -n my-namespace
   ```

   To see what a specific revision contains, such as its image tag, add `--revision`:

   ```bash
   kubectl rollout history deployment/my-app -n my-namespace --revision=4
   ```

3. Roll back. This command returns to the revision just before the current one:

   ```bash
   kubectl rollout undo deployment/my-app -n my-namespace
   ```

   To go to a specific revision, name it:

   ```bash
   kubectl rollout undo deployment/my-app -n my-namespace --to-revision=4
   ```

4. Watch the rollback until it finishes, then check the pods.

   ```bash
   kubectl rollout status deployment/my-app -n my-namespace
   kubectl get pods -n my-namespace -l app=my-app
   ```

   The rollback replaces pods in the same way as a normal update. It follows the `maxSurge` and `maxUnavailable` settings of the Deployment, so it can take a few minutes.

5. Confirm that the application works. Check error rates, logs, and a few real requests.

## Example

Suppose that revision 5 deployed image `my-app:1.8.0`, and that version returns errors. Revision 4 used `my-app:1.7.2`. You run `kubectl rollout undo deployment/my-app --to-revision=4`. Kubernetes then creates revision 6 with the pod template of revision 4, and revision 4 disappears from the history list. A rollback always creates a new revision number. It does not move the Deployment back to the old number.

## Watch out for

- The rollback only changes the pod template. It does not undo changes to ConfigMaps, Secrets, Services, or database schema migrations. If the bad release changed one of those, you must revert that change separately.
- Kubernetes keeps only the number of old revisions that `spec.revisionHistoryLimit` allows. The default is 10. If you set it to 0, you can't use `rollout undo`.
- If you deploy from YAML files with `kubectl apply`, the files still contain the bad version. The next `apply` will deploy it again. Fix the files too.
- If you use a GitOps tool such as Argo CD or Flux, the tool makes the cluster match the files in Git. It can undo your manual rollback within minutes. In that case, revert the commit in Git instead, or pause the tool's automatic sync first.
- If you deploy with Helm, use `helm history my-release` and `helm rollback my-release 4`. A Helm rollback restores all the resources in the release, including ConfigMaps and Services.
- The history output shows a reason for each change only if someone set the `kubernetes.io/change-cause` annotation. Set it in your deploy pipeline, so that you can find the right revision quickly during an incident.
