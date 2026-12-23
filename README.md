# Hi, I'm Abhinav

**DevOps | Flutter | Backend**

I build the path from a commit to a running app: tested, scanned and signed images, Kubernetes, GitOps and infrastructure as code. I also build the apps themselves, in Flutter, Node.js and Django, so I know both sides of a release.

[Portfolio](https://abhinavrajput.netlify.app/) · [LinkedIn](https://linkedin.com/in/iabhinavrajput) · [Email](mailto:abhinavtechee@gmail.com) · [X](https://x.com/iabhinavrajput)

## DevOps projects

One real app, taken step by step to production standard.

| Project | What it does |
|---|---|
| **[Secure CI/CD pipeline](https://github.com/iabhinavrajput/hisaab-bolo/blob/main/docs/ci-pipeline.md)** | Every pull request is tested on two kinds of storage and scanned by SonarQube and Trivy; a critical vulnerability that has a fix blocks the merge. Images for Intel and ARM are signed with Cosign and published with an SBOM. |
| **[GitOps platform on Kubernetes](https://github.com/iabhinavrajput/hisaab-bolo-platform)** | Helm chart, ArgoCD with dev, staging and production, and canary releases on a local cluster. Terraform for a VPC, EKS and RDS on AWS is written and tested, but not applied yet. |
| **[Monitoring](https://github.com/iabhinavrajput/hisaab-bolo-monitoring)** | What I am building now: Prometheus and Grafana first, then alerts, logs and practised failures. |

Measured on the local cluster, under live traffic:

- A broken release took itself back in 21 seconds. 2% of the requests in that time failed, and no saved entry was lost.
- A good release, a deleted pod and a drained machine: 0 failed requests.

## Apps and backends

| Project | Built with |
|---|---|
| **[Voice-first wage register](https://github.com/iabhinavrajput/hisaab-bolo)**, the app that the projects above run | Node.js, Express, PostgreSQL, React |
| **[Todo app](https://github.com/iabhinavrajput/todo_firebase)** | Flutter, GetX with MVVM, Firebase |
| **Realtime chat: [app](https://github.com/iabhinavrajput/chatapp-flutter-websocket) and [server](https://github.com/iabhinavrajput/websocket-chatapp-server)** | Flutter, Node.js, WebSocket |
| **[Todo app with a REST API](https://github.com/iabhinavrajput/todo_django)** | Python, Django REST Framework |

## Tools

| | |
|---|---|
| **Containers and Kubernetes** | Docker, Kubernetes, Helm, ArgoCD, Argo Rollouts |
| **CI/CD and security** | GitHub Actions, SonarQube, Trivy, Cosign |
| **Infrastructure and monitoring** | Terraform, AWS, Linux, Bash, Prometheus, Grafana |
| **Mobile** | Flutter, Dart, GetX, BLoC, Firebase |
| **Backend** | Node.js, Express, Django, PostgreSQL, WebSocket |
