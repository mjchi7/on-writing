For an internal tool with about 50 users, I'd lean strongly toward a **managed serverless platform** unless your organization already runs Kubernetes and has a team that supports it. Here's how I'd think about it.

## Why serverless is usually the better fit here

**The load is tiny.** 50 users will generate very little traffic, probably a handful of requests per second at peak and close to zero overnight and on weekends. Serverless platforms scale to zero, so you pay almost nothing when the tool isn't being used. A Kubernetes cluster costs money around the clock, even when it's idle.

**Operational overhead is much lower.** With Kubernetes, someone has to handle:
- Cluster upgrades (managed services like EKS, GKE, or AKS help, but you still own node pools, add-ons, and version bumps)
- Ingress, TLS certificates, DNS
- Monitoring, logging, and alerting setup
- Security patches, RBAC, network policies
- Helm charts or manifests, plus a deployment pipeline

With a managed serverless platform, most of that is handled for you. For a small internal tool, that maintenance burden can easily outweigh the time spent building the actual features.

**Faster to ship.** You can typically go from code to a running HTTPS endpoint in an afternoon.

## Good serverless options

- **Container-based serverless:** Google Cloud Run, AWS App Runner, Azure Container Apps. These are often the sweet spot. You package your app as a normal container, so you keep portability, and you avoid most of the function-specific constraints.
- **Function-as-a-service:** AWS Lambda, Azure Functions, Google Cloud Functions. These work well for event-driven or API-style tools, but they impose more constraints (timeouts, cold starts, packaging).
- **PaaS-style platforms:** Render, Fly.io, Heroku, Railway, Vercel (for web front ends). These are simple to use and fine for internal tools, as long as they meet your company's security and compliance requirements.

Pair that with a managed database (RDS, Cloud SQL, Azure SQL, etc.) and you have very little infrastructure to look after.

## When Kubernetes would make sense

Kubernetes becomes the better choice if:

- **Your company already has a shared platform team and cluster.** If deploying to the existing cluster is a well-trodden path with templates, CI/CD, and support, adding one more service costs little. In that case, using the existing platform may be the simplest option.
- **You need things serverless doesn't handle well**, such as long-running background workers, WebSockets with many persistent connections, GPU workloads, or unusual networking.
- **Strict compliance or on-premises requirements** rule out managed cloud services.
- **You expect this tool to grow into a larger system** with many services, and you already know you'll need Kubernetes for that. Even here, it's usually fine to start serverless and migrate later.

## Things to check before deciding

1. **Authentication.** Internal tools usually need SSO. Check that the platform integrates with your identity provider (for example, Google IAP, AWS Cognito or ALB auth, Azure Entra ID, or an auth proxy).
2. **Network access.** If the tool needs to reach internal databases or services in a private network, confirm the serverless option supports VPC connectivity.
3. **Cold starts.** If occasional delays of a second or two after idle periods would annoy users, set a minimum instance count of 1. For a small tool, this costs very little.
4. **Company standards.** Some organizations mandate a specific platform. Check with whoever owns infrastructure before choosing.

## Recommendation

- **No existing Kubernetes platform:** use a container-based serverless service like Cloud Run, App Runner, or Azure Container Apps, with a managed database. It's cheaper, faster to build, and far less work to operate.
- **A well-supported internal Kubernetes platform already exists:** deploying there is reasonable, because the operational cost has already been paid.

What you want to avoid is standing up a new Kubernetes cluster just for a 50-user internal tool. The cost and maintenance would be far out of proportion to what the tool needs.
