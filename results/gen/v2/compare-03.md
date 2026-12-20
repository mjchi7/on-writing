For an internal tool with about 50 users, use a managed serverless platform. The load is small, so Kubernetes would add operating work and cost with no real benefit. The main exception is if your company already runs a Kubernetes cluster that another team maintains.

## Why serverless fits this case

Fifty users create very little traffic. Even if every user is active at the same time, the tool probably handles a few requests per second. Serverless platforms such as AWS Lambda, Google Cloud Run, or Azure Container Apps handle this load easily.

- You don't manage servers, cluster upgrades, or node security patches. The provider does that work.
- You pay for actual use. An internal tool is often idle at night and on weekends, so the bill can be a few dollars per month.
- You can deploy with one command or a simple CI job. A new team member can learn the setup in a day.

## What Kubernetes would cost you

Kubernetes is a system that runs containers on a group of servers and restarts them when they fail. It is useful when you run many services with high or complex traffic. For one small tool, it brings these costs:

- Someone must set up and maintain the cluster, ingress, certificates, monitoring, and upgrades. This often takes several hours each month, even on a managed service such as EKS or GKE.
- A managed cluster has a fixed base cost. For example, the EKS control plane costs about $73 per month before you add any worker nodes.
- The team must learn many concepts, such as pods, deployments, services, and Helm charts.

## When Kubernetes is the better choice

Choose Kubernetes if your company already has a shared cluster with a platform team that runs it. In that case, you add one deployment to an existing system, and the extra work is small. Kubernetes also makes sense if the tool needs things that serverless platforms limit, such as long-running background jobs, a lot of local disk, or special network setup.

## Serverless limits to check

Serverless platforms have a few limits that you should check against your needs. Requests have a maximum run time, for example 15 minutes on Lambda and 60 minutes on Cloud Run. The first request after an idle period can be slow, often from a few hundred milliseconds to a few seconds, because the platform must start a new instance. For an internal tool, this delay is usually acceptable. If it is not, most platforms let you keep one instance always running for a small fee.
