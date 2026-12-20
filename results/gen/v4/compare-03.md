For an internal tool with about 50 users, a managed serverless platform is the better choice for most teams. The load is small, and the provider does almost all of the server maintenance. Choose Kubernetes only if your company already runs a Kubernetes cluster with a team that maintains it, so that one more service adds little work.

## What the two options are

Kubernetes is a system that runs containers on a group of servers, called a cluster. A container is a package that holds your application and everything it needs to run. Kubernetes starts containers, restarts them when they fail, and spreads them across the servers, which Kubernetes calls nodes. Managed versions, such as Amazon EKS, Google GKE, and Azure AKS, run the control plane for you. The control plane is the part of Kubernetes that decides where each container runs. Your team still chooses node sizes and upgrades the cluster. It also sets up ingress, which routes traffic from outside the cluster to your services, plus secrets, logging, and monitoring.

A managed serverless platform runs your code on servers that the provider manages. You upload code or a container image. The provider runs as many copies as the traffic needs, and it runs zero copies when no one uses the tool. AWS Lambda runs individual functions. Google Cloud Run and Azure Container Apps run containers.

## Why serverless fits this case

Fifty users create very little load. Suppose all 50 use the tool at once and each one sends a request every 2 to 5 seconds. That gives about 10 to 25 requests per second, and one small container can serve that.

Serverless costs less at this size. Amazon EKS charges $0.10 per hour for the control plane of each cluster, which is about $73 a month before you pay for any servers. A small production cluster with 2 or 3 nodes usually adds a few hundred dollars a month. Cloud Run and Lambda charge only for the time that requests run, and both have free monthly allowances. An internal tool with 50 users often costs a few dollars a month or less.

Maintenance work is the larger cost. A Kubernetes cluster needs regular version upgrades. On EKS, each Kubernetes minor version gets about 14 months of standard support, so you must upgrade at least once a year. Your team also updates node images and maintains the configuration files for deployments, services, and ingress. On a serverless platform, the provider does this work.

You can start faster. For example, one command deploys a container from your source code to Cloud Run:

```bash
gcloud run deploy my-tool --source . --region europe-west1
```

## Comparison

| | Managed serverless | Kubernetes |
|---|---|---|
| Maintenance work for your team | Very little | Cluster upgrades, node updates, networking, monitoring |
| Cost for 50 users | Often a few dollars a month | About $73 a month for the EKS control plane, plus the nodes |
| Time to the first deploy | Hours | Days to weeks without an existing cluster |
| Long-running work | Limited, for example 15 minutes per Lambda call | No time limit |
| Control over networking and the runtime | Only the options that the provider offers | Full control |
| Moving to another provider | Hard for function platforms, easier for container platforms | Easier, because all major clouds offer Kubernetes |

## Points to watch with serverless

- After a period with no traffic, the platform must start a new copy of your code before it can answer the first request. This delay is called a cold start. It can take from a few hundred milliseconds to several seconds. For an internal tool, this delay is usually acceptable. If it is not, Cloud Run lets you keep a minimum number of copies running for a small fixed cost.
- Many short-lived copies can open too many connections to a relational database. Put a connection pooler between the code and the database, such as Amazon RDS Proxy or PgBouncer. A connection pooler keeps a small set of open connections and shares them among the copies.
- Lambda stops any call after 15 minutes. Run long batch jobs as a separate job, for example with Cloud Run jobs.
- Code that is written around Lambda's event format is hard to move to another platform. If you want to keep the option to move, package the tool as a standard container and use a container service such as Cloud Run or Azure Container Apps. You can then move the same container to Kubernetes later if your needs grow.

## When to choose Kubernetes

- Your company already has a cluster, a platform team, and a standard deploy pipeline. One more small service then adds little work.
- The tool must run on your own servers, for example because of rules about where data may be stored.
- The tool is one of many services that need fine control over networking, long-running processes, or special hardware such as GPUs.
