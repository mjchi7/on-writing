Use a managed serverless platform. An internal tool with about 50 users gets very little traffic. Kubernetes would add a lot of setup and ongoing maintenance that this tool does not need. Choose Kubernetes only if your company already runs a Kubernetes cluster that a platform team maintains for you.

## Why serverless fits this tool

By "managed serverless platform", I mean a service such as AWS Lambda, Google Cloud Run, Azure Container Apps, or a platform such as Vercel or Render. You give the platform your code or a container image. The platform runs it, scales it, and patches the servers.

- The load is small. Fifty users may send a few requests per second at the busiest time. One small instance can handle this.
- The cost is low. Most serverless platforms charge per request or per second of use. A tool that sits idle at night and on weekends costs very little. Many such tools cost a few dollars a month or fall within a free tier.
- The operations work is small. The provider handles servers, operating system patches, scaling, and much of the security. Your team does not need anyone on call for the infrastructure.
- The setup is fast. A developer can usually deploy a first version in a day.

## What Kubernetes would cost you

Kubernetes is a system that runs and manages containers on a group of servers. It is flexible, but a team must do a lot of work to run it:

- Someone must create and upgrade the cluster. Kubernetes releases a new minor version about three times a year. Each version gets about a year of support.
- Someone must set up networking, ingress, TLS certificates, logging, monitoring, and secrets.
- The team must learn Kubernetes concepts such as pods, deployments, services, and Helm charts.
- A managed control plane, such as EKS or GKE, costs about $70 a month on many providers. The worker nodes cost extra and run all the time.

For a 50-user tool, most of this work brings no benefit.

## Limits of serverless to check

Check these points before you choose a platform:

- Cold starts. The first request after an idle period can take one second or more. You can often pay to keep one instance warm. Users of an internal tool usually accept a short delay.
- Time limits. Some platforms stop a request after a fixed time. For example, AWS Lambda stops a function after 15 minutes. Long batch jobs may need a different service.
- Persistent connections. WebSockets and long-running background workers work on some platforms, such as Cloud Run, but not well on others.
- Database connections. Many short-lived instances can open too many database connections. Use a connection pooler or a serverless-friendly database.
- Vendor lock-in. A container-based platform, such as Cloud Run, makes it easier to move later.

## When Kubernetes is the better choice

Kubernetes makes sense in these cases:

- Your company already runs a shared cluster, and a platform team maintains it. Then adding one more service costs little.
- The tool needs parts that serverless platforms do not support, such as special hardware or custom networking.
- Company policy requires all services to run on Kubernetes.

If none of these apply, start with serverless. If the tool grows a lot, you can package it as a container and move it to Kubernetes later.
