<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Abhinav. DevOps, Flutter, Backend. A release goes from commit through test, scan, sign and canary to live; a bad release is taken back in 21 seconds." src="assets/banner-light.svg" width="100%">
</picture>

I build the path from a commit to a running app: tested, scanned and signed images, Kubernetes, GitOps and infrastructure as code. I also build the apps themselves in Flutter, Node.js and Django, so I know both sides of a release.

[![Portfolio](https://img.shields.io/badge/Portfolio-1f6feb?style=flat-square&logo=netlify&logoColor=white)](https://abhinavrajput.netlify.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0a66c2?style=flat-square)](https://linkedin.com/in/iabhinavrajput)
[![X](https://img.shields.io/badge/X-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/iabhinavrajput)

## Two apps, taken to production standard

| Project | What it does | Status |
|---|---|---|
| **[Secure CI/CD pipeline](https://github.com/iabhinavrajput/hisaab-bolo/blob/main/docs/ci-pipeline.md)** | Tests on two kinds of storage, SonarQube and Trivy on every pull request. A high or critical vulnerability that has a fix blocks the merge. Images for Intel and ARM are signed with Cosign and carry an SBOM. | [![ci](https://github.com/iabhinavrajput/hisaab-bolo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/iabhinavrajput/hisaab-bolo/actions/workflows/ci.yml) |
| **[GitOps platform](https://github.com/iabhinavrajput/hisaab-bolo-platform)** | Helm and ArgoCD run dev, staging and production from Git, with canary releases that take themselves back. Terraform for a VPC, EKS and RDS on AWS is written and tested, but not applied yet. | [![checks](https://github.com/iabhinavrajput/hisaab-bolo-platform/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/iabhinavrajput/hisaab-bolo-platform/actions/workflows/checks.yml)<br>Runs on a local cluster; EKS is next |
| **[Monitoring](https://github.com/iabhinavrajput/hisaab-bolo-monitoring)** | Metrics, logs and dashboards for every copy of the app, alerts in Slack with a runbook for each, load tests with k6, and failures made on purpose. | [![checks](https://github.com/iabhinavrajput/hisaab-bolo-monitoring/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/iabhinavrajput/hisaab-bolo-monitoring/actions/workflows/checks.yml)<br>Runs on a local cluster |
| **[Flutter mobile CI/CD](https://github.com/iabhinavrajput/flutter-mobile-cicd)** | Every pull request is formatted, analyzed, tested and built into an Android app. A merge to `main` signs the app and sends it to the testers through Firebase App Distribution. No Google key is stored in GitHub: only runs of `main` get access, for ten minutes. | [![ci](https://github.com/iabhinavrajput/flutter-mobile-cicd/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/iabhinavrajput/flutter-mobile-cicd/actions/workflows/ci.yml)<br>From merge to testers in under 7 minutes |

## What I measured

On a local three-node cluster, with traffic running the whole time:

| What happened | Result |
|---|---|
| A broken version was released | Taken back by itself in **21 s**; 2% of requests failed, no saved entry was lost |
| A good version was released | Live in **23 s**, **0** of 1,876 requests failed |
| A pod was deleted | **0** of 360 requests failed |
| A machine was drained | **0** of 792 requests failed |
| [A copy crashed](https://github.com/iabhinavrajput/hisaab-bolo-monitoring/blob/main/incidents/2026-12-24-app-crashed.md) | **1** of 901 requests failed, two copies again after 4 s |
| [The database stopped](https://github.com/iabhinavrajput/hisaab-bolo-monitoring/blob/main/incidents/2026-12-24-database-stopped.md) | Requests failed until it was back; message in Slack after **62 s**, no saved entry was lost |

The scripts that produced these numbers are in the [platform](https://github.com/iabhinavrajput/hisaab-bolo-platform/tree/main/scripts) and [monitoring](https://github.com/iabhinavrajput/hisaab-bolo-monitoring/tree/main/scripts) repositories.

The Flutter app, on GitHub's machines: from a merge to the testers in [**6 min 45 s**](https://github.com/iabhinavrajput/flutter-mobile-cicd/actions/runs/51429302920), with **13** tests on the way. The analyzer's findings went from 85 to **0**.

## Tools

**Containers and Kubernetes**<br>
![Docker](https://img.shields.io/badge/Docker-2496ed?style=flat-square&logo=docker&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker%20Compose-1d63ed?style=flat-square&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326ce5?style=flat-square&logo=kubernetes&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0f1689?style=flat-square&logo=helm&logoColor=white)
![Kustomize](https://img.shields.io/badge/Kustomize-2a5bb8?style=flat-square&logo=kubernetes&logoColor=white)
![Argo CD](https://img.shields.io/badge/Argo%20CD-c84c27?style=flat-square&logo=argo&logoColor=white)
![Argo Rollouts](https://img.shields.io/badge/Argo%20Rollouts-c84c27?style=flat-square&logo=argo&logoColor=white)
![kind](https://img.shields.io/badge/kind-326ce5?style=flat-square)

**CI/CD and security**<br>
![Git](https://img.shields.io/badge/Git-c9371c?style=flat-square&logo=git&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088ff?style=flat-square&logo=githubactions&logoColor=white)
![SonarQube](https://img.shields.io/badge/SonarQube-126ed3?style=flat-square)
![Trivy](https://img.shields.io/badge/Trivy-1904da?style=flat-square&logo=trivy&logoColor=white)
![Cosign](https://img.shields.io/badge/Cosign-4a3a8a?style=flat-square)
![Firebase App Distribution](https://img.shields.io/badge/Firebase%20App%20Distribution-b8410f?style=flat-square&logo=firebase&logoColor=white)
![Workload Identity Federation](https://img.shields.io/badge/Workload%20Identity%20Federation-1a66c9?style=flat-square&logo=googlecloud&logoColor=white)

**Infrastructure and monitoring**<br>
![Terraform](https://img.shields.io/badge/Terraform-844fba?style=flat-square&logo=terraform&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232f3e?style=flat-square)
![Linux](https://img.shields.io/badge/Linux-333333?style=flat-square&logo=linux&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-3e6b1f?style=flat-square&logo=gnubash&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776ab?style=flat-square&logo=python&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-c4421a?style=flat-square&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-b35900?style=flat-square&logo=grafana&logoColor=white)
![Loki](https://img.shields.io/badge/Loki-8a5a00?style=flat-square)
![Alloy](https://img.shields.io/badge/Alloy-a8431a?style=flat-square)
![k6](https://img.shields.io/badge/k6-6a4fe0?style=flat-square&logo=k6&logoColor=white)

The Terraform code for AWS covers VPC, EKS, RDS, IAM, S3 and Secrets Manager. It is tested, but not applied yet.

**Mobile**<br>
![Flutter](https://img.shields.io/badge/Flutter-02569b?style=flat-square&logo=flutter&logoColor=white)
![Dart](https://img.shields.io/badge/Dart-0b5a8a?style=flat-square&logo=dart&logoColor=white)
![Firebase](https://img.shields.io/badge/Firebase-b8410f?style=flat-square&logo=firebase&logoColor=white)
![GetX](https://img.shields.io/badge/GetX-7a2fa8?style=flat-square)
![BLoC](https://img.shields.io/badge/BLoC-0b6fa8?style=flat-square)

**Backend and web**<br>
![Node.js](https://img.shields.io/badge/Node.js-3c7a35?style=flat-square&logo=nodedotjs&logoColor=white)
![Express](https://img.shields.io/badge/Express-333333?style=flat-square&logo=express&logoColor=white)
![Django](https://img.shields.io/badge/Django-092e20?style=flat-square&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=flat-square&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-2e7d32?style=flat-square&logo=mongodb&logoColor=white)
![WebSocket](https://img.shields.io/badge/WebSocket-555555?style=flat-square)
![React](https://img.shields.io/badge/React-14708a?style=flat-square&logo=react&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-8a6d00?style=flat-square&logo=javascript&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178c6?style=flat-square&logo=typescript&logoColor=white)

## Apps and backends

- **[Voice-first wage register](https://github.com/iabhinavrajput/hisaab-bolo)**: the app that runs on the platform above. Node.js, Express, PostgreSQL, React.
- **[Todo app](https://github.com/iabhinavrajput/flutter-mobile-cicd)**: the app that goes through the mobile pipeline above. Flutter, GetX with MVVM, Firebase Authentication, Realtime Database and Storage.
- **Realtime chat**: a Flutter [app](https://github.com/iabhinavrajput/chatapp-flutter-websocket) and its Node.js [server](https://github.com/iabhinavrajput/websocket-chatapp-server) over WebSocket.
- **[Todo with a REST API](https://github.com/iabhinavrajput/todo_django)**: Python, Django REST Framework.
