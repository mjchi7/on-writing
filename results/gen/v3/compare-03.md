For an internal tool with about 50 users, pick a managed serverless platform unless your company already runs a Kubernetes cluster that your team can deploy to. The load from 50 users is very small. A serverless platform runs this load for a few dollars per month, and your team does not have to maintain servers or a cluster.

## Why serverless fits this case

Fifty internal users might send a few thousand requests per day, mostly during working hours. A serverless platform, such as AWS Lambda, Google Cloud Run, or Azure Container Apps, scales down to zero when no one uses the tool. You pay only for the requests.

Here is a rough cost example. Suppose the tool gets 5,000 requests per day, and each request runs for 200 ms with 512 MB of memory. That is about 150,000 requests per month. On most serverless platforms, this load fits inside the free tier or costs a few dollars per month.

A Kubernetes cluster costs more before you deploy anything. A managed control plane, such as EKS or GKE Standard, costs about $70 per month. You also pay for at least two or three worker nodes so that the tool stays up during node updates.

The bigger cost is time. Someone on the team must upgrade the cluster several times per year and manage ingress, certificates, secrets, and monitoring. That work can take more hours than building the tool.

## Comparison

| | Managed serverless | Kubernetes |
|---|---|---|
| Monthly cost at 50 users | Usually under $20 | Usually $150 or more, even when idle |
| Ops work for your team | Very little | Cluster upgrades, node pools, ingress, and monitoring |
| Time to first deploy | Hours | Days, if you build the cluster yourself |
| Long-running jobs and background workers | Limited, depending on the platform | Fully supported |
| Control over networking and runtime | Limited | Full |
| Cold starts | Yes, often 0.5 to several seconds after idle time | No |
| Risk of lock-in to one vendor | Higher | Lower |

## When Kubernetes is the better choice

- Your company already runs a shared cluster with a platform team, CI/CD templates, and monitoring. Then deploying one more service costs little, and it matches what other teams do.
- The tool needs long-running processes, such as jobs that run for more than 15 minutes on Lambda or more than 60 minutes on Cloud Run.
- The tool needs software that serverless platforms do not support, such as a GPU, a sidecar process, or special network settings.
- Company policy requires that all workloads run on infrastructure that you control.

## Caveats for serverless

- The first request after an idle period can be slow because of the cold start. For an internal tool, this delay is usually acceptable. If not, Cloud Run and Lambda can keep one instance warm for a small fee.
- The database still needs a home. Use a managed database such as Cloud SQL, RDS, or a serverless database. Watch the connection limits, because each serverless instance opens its own connections.
- Package the tool as a standard container image if possible. Cloud Run and Azure Container Apps accept containers, so you can move the image to Kubernetes later without a rewrite.
- Put the tool behind your company's single sign-on. Most platforms support this through an identity-aware proxy or a gateway.
