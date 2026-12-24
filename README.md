# AccuKnox DevOps Trainee Assessment

![CI/CD Pipeline](https://github.com/veekshithpoojary81-stack/AccuKnox-DevOps-Assessment/actions/workflows/ci.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat&logo=kubernetes&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat&logo=linux&logoColor=black)
![Traefik](https://img.shields.io/badge/Traefik-24A1C1?style=flat&logo=traefikproxy&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0F1689?style=flat&logo=helm&logoColor=white)

**Submitted by:** Veekshith Poojary  
**Position:** DevOps Trainee  
**Organization:** AccuKnox

---

## Overview

This repository contains my implementation of the AccuKnox DevOps Trainee practical assessment.

The project demonstrates containerization, Kubernetes orchestration, automated CI/CD, secure HTTPS communication, Linux system monitoring and web server log analysis.

The Wisecow application is containerized using Docker and deployed on a local Kubernetes cluster using Kind. GitHub Actions automates image building, application testing, registry publishing and Kubernetes deployment.

Two Python automation scripts provide system resource monitoring and web server access log analysis.

---

## Table of Contents

- [Assessment Requirements](#assessment-requirements)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [System Architecture](#system-architecture)
- [Problem 1 – Wisecow Application](#problem-1--wisecow-application)
- [Docker Containerization](#docker-containerization)
- [Kubernetes Deployment](#kubernetes-deployment)
- [CI/CD Pipeline](#cicd-pipeline)
- [TLS and HTTPS Configuration](#tls-and-https-configuration)
- [Problem 2 – Python Automation](#problem-2--python-automation)
- [System Health Monitoring](#system-health-monitoring)
- [Web Server Log Analyzer](#web-server-log-analyzer)
- [Testing and Validation](#testing-and-validation)
- [Security Practices](#security-practices)
- [Challenges and Solutions](#challenges-and-solutions)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Assessment Requirements

| Requirement | Implementation | Status |
|---|---|---|
| Docker containerization | Debian-based Docker image | ✅ Completed |
| Kubernetes deployment | Deployment with two replicas | ✅ Completed |
| Kubernetes Service | ClusterIP Service | ✅ Completed |
| Automated image building | GitHub Actions | ✅ Completed |
| Container registry | GitHub Container Registry | ✅ Completed |
| Automated Kubernetes deployment | Self-hosted runner and Kind | ✅ Completed |
| Secure TLS communication | Traefik and Kubernetes TLS Secret | ✅ Completed |
| Linux system health monitoring | Python and psutil | ✅ Completed |
| Web server log analysis | Python, regex and Counter | ✅ Completed |

Both Problem 1 challenge goals have been implemented and tested in the local Kubernetes environment.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Application containerization |
| Kubernetes | Container orchestration |
| Kind | Local Kubernetes cluster |
| kubectl | Kubernetes resource management |
| GitHub Actions | Continuous integration and deployment |
| GHCR | Docker image storage and versioning |
| Helm | Kubernetes package management |
| Traefik | Ingress routing and TLS termination |
| OpenSSL | TLS certificate generation |
| Bash | Wisecow application |
| Socat | Concurrent network connection handling |
| Python | Automation scripting |
| psutil | System resource monitoring |
| Git and GitHub | Version control |

### Tested Environment

| Component | Version |
|---|---|
| Docker Engine | 29.10.2 |
| Kubernetes | v1.37.0 |
| kubectl | v1.36.1 |
| Kind | v0.33.0 |
| Helm | v4.1.4 |
| Traefik | v3.8.2 |
| OpenSSL | 3.5.7 |
| Python container | 3.13-slim |
| psutil | 7.2.2 |

---

## Repository Structure

```text
AccuKnox-DevOps-Assessment/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
│
├── scripts/
│   ├── logs/
│   │   └── access.log
│   ├── system_health.py
│   ├── log_analyzer.py
│   └── requirements.txt
│
├── docs/
│   ├── screenshots/
│   └── UPSTREAM_README.md
│
├── .dockerignore
├── .gitattributes
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
└── wisecow.sh
```

Generated reports, private keys, certificates and temporary log files are excluded from version control.

---

## System Architecture

```mermaid
flowchart TD
    A[Client] -->|HTTPS 8443| B[Kubernetes Port Forward]

    subgraph K[Kind Kubernetes Cluster]
        B -->|HTTPS 443| C[Traefik Ingress Controller]

        D[Kubernetes TLS Secret] -.-> C

        E[Ingress Rules] -.-> C

        C -->|HTTP 80| F[Wisecow ClusterIP Service]

        F -->|Port 4499| G[Wisecow Pod 1]
        F -->|Port 4499| H[Wisecow Pod 2]

        I[Kubernetes Deployment] --> J[ReplicaSet]

        J -.-> G
        J -.-> H
    end

    style A fill:#1565c0,color:#fff
    style C fill:#00838f,color:#fff
    style D fill:#6a1b9a,color:#fff
    style F fill:#283593,color:#fff
    style G fill:#2e7d32,color:#fff
    style H fill:#2e7d32,color:#fff
```

### Request Flow

1. The client sends an HTTPS request to `wisecow.local`.
2. Local port forwarding routes the request to Traefik.
3. Traefik terminates TLS using the Kubernetes TLS Secret.
4. The Ingress routes the request to the Wisecow Service.
5. The Service forwards traffic to an available application pod.
6. Wisecow generates a random quote and returns an HTTP response.

The application runs with two replicas on a single-node Kind cluster. This provides pod-level recovery within the local environment.

---

# Problem 1 – Wisecow Application

## Application Overview

Wisecow is a lightweight Bash-based web application that generates random quotes and displays them using an ASCII cow.

The original application was obtained from:

[Original Wisecow Repository](https://github.com/nyrahul/wisecow)

### Application Dependencies

| Dependency | Function |
|---|---|
| Bash | Executes application logic |
| Fortune | Generates random quotes |
| Cowsay | Generates ASCII cow output |
| Socat | Handles network connections |

### Application Improvements

The original Netcat-based implementation experienced intermittent connection resets during concurrent browser requests and Kubernetes health checks.

The application was updated with:

- Socat-based concurrent connection handling.
- A maximum of 20 concurrent child processes.
- HTTP response headers.
- Correct HTTP line endings.
- Content-Length calculation.
- Request timeouts.
- Dependency validation.
- Request logging.

### Application Screenshot

![Wisecow Application](docs/screenshots/wisecow-app.png)

---

## Getting Started

### Prerequisites

Install the following tools:

- Git
- Docker Desktop or Docker Engine
- Kubernetes CLI
- Kind
- Helm
- OpenSSL
- Python 3, for native script execution

The commands below use Windows PowerShell and Linux-based Docker containers.

### Clone the Repository

```powershell
git clone https://github.com/veekshithpoojary81-stack/AccuKnox-DevOps-Assessment.git
```

```powershell
cd AccuKnox-DevOps-Assessment
```

Access to the repository is required while it remains private.

---

## Docker Containerization

### Dockerfile

The application uses a lightweight Debian base image with the required dependencies.

[View Dockerfile](Dockerfile)

### Container Configuration

| Property | Value |
|---|---|
| Base image | debian:bookworm-slim |
| Application port | 4499 |
| Application user | wisecow |
| User ID | 10001 |
| Working directory | /home/wisecow |
| Runtime | Bash and Socat |

### Build the Docker Image

```powershell
docker build -t wisecow:v3 .
```

### Verify the Image

```powershell
docker images wisecow
```

### Run the Container

```powershell
docker run -d --name wisecow-local -p 127.0.0.1:4499:4499 wisecow:v3
```

### Test the Application

```powershell
curl.exe -i http://127.0.0.1:4499
```

Open the application in a browser:

http://localhost:4499

### Check Application Logs

```powershell
docker logs wisecow-local
```

### Stop the Standalone Container

```powershell
docker stop wisecow-local
```

### Container Security

The Dockerfile includes:

- Non-root execution.
- Minimal package installation.
- Package cache cleanup.
- Explicit file ownership and execution permissions.
- A dedicated application working directory.
- A `.dockerignore` file to reduce the build context.

---

## Kubernetes Deployment

The application is deployed using Kubernetes manifests and a local Kind cluster.

### Kubernetes Resources

| Resource | Configuration |
|---|---|
| Cluster | accuknox |
| Namespace | default |
| Deployment | wisecow-deployment |
| Replicas | 2 |
| Service | wisecow-service |
| Service type | ClusterIP |
| Service port | 80 |
| Container port | 4499 |
| Ingress | wisecow-ingress |

### Kubernetes Manifests

- [Deployment](k8s/deployment.yaml)
- [Service](k8s/service.yaml)
- [Ingress](k8s/ingress.yaml)

### Step 1 – Create the Cluster

```powershell
kind create cluster --name accuknox
```

### Step 2 – Verify Cluster Status

```powershell
kubectl --context kind-accuknox get nodes
```

### Step 3 – Load the Docker Image

```powershell
kind load docker-image wisecow:v3 --name accuknox
```

### Step 4 – Create the Deployment

```powershell
kubectl --context kind-accuknox apply -f k8s/deployment.yaml
```

### Step 5 – Create the Service

```powershell
kubectl --context kind-accuknox apply -f k8s/service.yaml
```

### Step 6 – Verify Deployment

```powershell
kubectl --context kind-accuknox rollout status deployment/wisecow-deployment --timeout=180s
```

```powershell
kubectl --context kind-accuknox get deployments
kubectl --context kind-accuknox get pods -o wide
kubectl --context kind-accuknox get services
```

### Kubernetes Deployment Screenshot

![Kubernetes Deployment](docs/screenshots/kubernetes.png)

### Access the Kubernetes Application

```powershell
kubectl --context kind-accuknox port-forward service/wisecow-service 8080:80
```

Open:

http://localhost:8080

Keep the port-forwarding terminal running while accessing the application.

### Resource Management

| Resource | Request | Limit |
|---|---:|---:|
| CPU | 50m | 200m |
| Memory | 32Mi | 128Mi |

### Health Checks

| Probe | Purpose |
|---|---|
| Readiness probe | Determines whether the pod can receive traffic |
| Liveness probe | Detects an unresponsive application and triggers container recovery |

### Self-Healing Validation

Pod recovery was tested by deleting one running application pod and observing Kubernetes automatically create a replacement.

```mermaid
flowchart TD
    A[Two Running Pods] --> B[One Pod Deleted]
    B --> C[ReplicaSet Detects Missing Pod]
    C --> D[Replacement Pod Created]
    D --> E{Readiness Probe Passed?}
    E -->|No| F[Wait and Retry]
    F --> E
    E -->|Yes| G[Two Ready Replicas Restored]
```

During testing, the replacement pod reached the Ready state at approximately 11 seconds of age.

### Rolling Updates

Kubernetes rolling updates were tested by upgrading the application from `wisecow:v2` to `wisecow:v3`.

The deployment successfully replaced the previous pods with updated replicas.

```powershell
kubectl --context kind-accuknox rollout history deployment/wisecow-deployment
```

To roll back to an available previous revision when required:

```powershell
kubectl --context kind-accuknox rollout undo deployment/wisecow-deployment
```

---

## CI/CD Pipeline

GitHub Actions automates application validation, Docker image building, container testing, registry publishing and Kubernetes deployment.

[View CI/CD Workflow](.github/workflows/ci.yml)

[View GitHub Actions Runs](https://github.com/veekshithpoojary81-stack/AccuKnox-DevOps-Assessment/actions)

### CI/CD Architecture

```mermaid
flowchart TD
    A[Developer] --> B[Push to Main Branch]

    subgraph CI[Continuous Integration]
        B --> C[GitHub Hosted Ubuntu Runner]
        C --> D[Validate Bash Syntax]
        D --> E[Build Docker Image]
        E --> F[Run Application Smoke Test]
        F --> G{Tests Passed?}
        G -->|No| H[Stop Pipeline]
        G -->|Yes| I[Publish Image to GHCR]
        I --> J[Save Docker Image Archive]
        J --> K[Upload Workflow Artifact]
    end

    subgraph CD[Continuous Deployment]
        K --> L[Windows Self-hosted Runner]
        L --> M[Verify Docker and Kubernetes]
        M --> N[Download Image Artifact]
        N --> O[Load Image into Kind]
        O --> P[Update Deployment Image]
        P --> Q[Verify Rolling Update]
        Q --> R[Verify Commit Image]
        R --> S[Deployment Successful]
    end

    style C fill:#1565c0,color:#fff
    style I fill:#6a1b9a,color:#fff
    style L fill:#ef6c00,color:#fff
    style S fill:#2e7d32,color:#fff
    style H fill:#c62828,color:#fff
```

### Continuous Integration

The CI job runs on a GitHub-hosted Ubuntu runner.

It performs the following operations:

1. Checks out the repository.
2. Validates Bash syntax.
3. Builds the Docker image.
4. Starts a temporary application container.
5. Verifies HTTP response and expected HTML content.
6. Removes the test container.
7. Authenticates with GitHub Container Registry.
8. Publishes versioned Docker images.
9. Uploads the Docker image archive as a workflow artifact.

### Continuous Deployment

The CD job starts after successful completion of CI.

It runs on a Windows self-hosted GitHub Actions runner with access to the local Kind cluster.

The deployment job:

1. Verifies Docker and Kubernetes availability.
2. Downloads the tested Docker image artifact.
3. Loads the archive into Kind.
4. Updates the Kubernetes deployment.
5. Waits for the rolling update to complete.
6. Verifies the deployed image against the Git commit SHA.
7. Displays Kubernetes resource status.

Deployment diagnostics run automatically if the job fails.

### Pipeline Configuration

| Property | Configuration |
|---|---|
| Trigger | Push to main |
| Manual execution | workflow_dispatch |
| CI runner | ubuntu-latest |
| CD runner | Self-hosted Windows x64 |
| Container registry | GHCR |
| Image versioning | Git commit SHA and latest |
| Artifact retention | 1 day |
| Deployment strategy | Rolling update |
| Deployment target | kind-accuknox |

### Pipeline Overview

![CI/CD Pipeline](docs/screenshots/cicd-pipeline.png)

### Continuous Integration Execution

![CI Build](docs/screenshots/ci-build.png)

### Continuous Deployment Execution

![CD Deployment](docs/screenshots/cd-deployment.png)

### Verified Pipeline Results

| Workflow | Build and Test | Kubernetes Deployment |
|---|---:|---:|
| Run #4 | 33 seconds | 1 minute 49 seconds |
| Run #6 | 29 seconds | 2 minutes 7 seconds |

Both workflow runs successfully completed the build and deployment jobs.

### Container Registry

Docker images are published to GitHub Container Registry.

```text
ghcr.io/veekshithpoojary81-stack/wisecow
```

The pipeline publishes two tags for each successful build:

- `latest`
- Full Git commit SHA

Commit-specific tags make deployments traceable to their corresponding source code revisions.

Authenticated users with package access can pull the image:

```powershell
docker pull ghcr.io/veekshithpoojary81-stack/wisecow:latest
```

![GitHub Container Registry](docs/screenshots/ghcr.png)

### Self-Hosted Runner Setup

To reproduce automatic deployment on a separate Windows machine:

1. Create and configure the local Kind cluster.
2. Deploy the initial Kubernetes manifests.
3. Open repository Settings → Actions → Runners.
4. Select New self-hosted runner.
5. Choose Windows x64.
6. Follow GitHub's generated runner registration instructions.
7. Ensure Docker, Kind and kubectl are available to the runner.
8. Start the runner.

```powershell
.\run.cmd
```

The runner should display:

```text
Listening for Jobs
```

The current CD workflow is restricted to the private repository and the main branch.

The self-hosted runner and Docker Desktop must remain available during deployment. Registration tokens and runner credentials are excluded from the repository.

---

## TLS and HTTPS Configuration

HTTPS communication is implemented using Traefik Ingress Controller, OpenSSL and Kubernetes TLS Secrets.

### TLS Architecture

```mermaid
flowchart TD
    A[HTTPS Client] -->|Local Port 8443| B[Port Forward]
    B -->|Port 443| C[Traefik]
    D[Self-Signed Certificate] --> E[Kubernetes TLS Secret]
    E -.-> C
    C -->|TLS Termination| F[Ingress Routing]
    F -->|HTTP 80| G[Wisecow Service]
    G --> H[Pod 1]
    G --> I[Pod 2]

    style C fill:#00838f,color:#fff
    style E fill:#6a1b9a,color:#fff
    style H fill:#2e7d32,color:#fff
    style I fill:#2e7d32,color:#fff
```

TLS terminates at Traefik. Communication between Traefik and the application Service uses HTTP inside the cluster.

### Step 1 – Install Traefik

```powershell
helm repo add traefik https://traefik.github.io/charts
helm repo update
```

```powershell
helm upgrade --install traefik traefik/traefik --version 43.3.1 --namespace traefik --create-namespace --kube-context kind-accuknox --set service.spec.type=ClusterIP --wait --timeout 5m
```

Verify the installation:

```powershell
kubectl --context kind-accuknox get pods -n traefik
kubectl --context kind-accuknox get svc -n traefik
kubectl --context kind-accuknox get ingressclass
```

### Step 2 – Generate TLS Certificates

Create a certificate directory outside the Git repository.

```powershell
$certDir = Join-Path $HOME "wisecow-certs"
New-Item -ItemType Directory -Path $certDir -Force
```

For Git for Windows installations:

```powershell
$openssl = "C:\Program Files\Git\usr\bin\openssl.exe"
```

Generate the certificate and private key:

```powershell
& $openssl req -x509 -newkey rsa:2048 -sha256 -noenc -days 365 -keyout "$certDir\wisecow.key" -out "$certDir\wisecow.crt" -subj "/CN=wisecow.local" -addext "subjectAltName=DNS:wisecow.local,DNS:localhost,IP:127.0.0.1"
```

### Step 3 – Create the Kubernetes TLS Secret

```powershell
kubectl --context kind-accuknox create secret tls wisecow-tls --cert="$certDir\wisecow.crt" --key="$certDir\wisecow.key" -n default
```

### Step 4 – Deploy the Ingress

```powershell
kubectl --context kind-accuknox apply -f k8s/ingress.yaml
```

```powershell
kubectl --context kind-accuknox get ingress
kubectl --context kind-accuknox describe ingress wisecow-ingress
```

![Kubernetes Ingress](docs/screenshots/ingress.png)

### Step 5 – Access the HTTPS Endpoint

Start port forwarding:

```powershell
kubectl --context kind-accuknox port-forward -n traefik service/traefik 8443:443
```

In another PowerShell terminal:

```powershell
$certDir = Join-Path $HOME "wisecow-certs"
```

```powershell
curl.exe -v --cacert "$certDir\wisecow.crt" --resolve "wisecow.local:8443:127.0.0.1" https://wisecow.local:8443/
```

### Certificate Validation

![TLS Certificate Validation](docs/screenshots/tls-certificate.png)

### HTTPS Application Response

![HTTPS Verification](docs/screenshots/https-verification.png)

### TLS Testing Results

| Test | Result |
|---|---|
| TLS certificate creation | Passed |
| Kubernetes TLS Secret | Passed |
| Ingress configuration | Passed |
| Certificate hostname validation | Passed |
| HTTPS connection | Passed |
| HTTP 200 response | Passed |

The HTTPS test uses an explicitly trusted self-signed certificate without disabling certificate verification.

For production deployment, the self-signed certificate should be replaced with a certificate issued by a trusted certificate authority and managed through an appropriate renewal process.

---

# Problem 2 – Python Automation

Two Python automation utilities were implemented and tested inside Linux Docker containers.

| Script | Purpose |
|---|---|
| [system_health.py](scripts/system_health.py) | Linux resource monitoring and threshold alerts |
| [log_analyzer.py](scripts/log_analyzer.py) | Web server access log analysis |

Both scripts support command-line execution and generate persistent reports or logs.

---

## System Health Monitoring

### Objective

Monitor Linux system resource utilization and generate alerts when configured thresholds are exceeded.

### Features

- CPU utilization monitoring.
- Memory utilization monitoring.
- Root filesystem usage monitoring.
- Process counting.
- Top five memory-consuming processes.
- Configurable thresholds.
- Timestamped logging.
- Console and file-based alerts.
- Error handling.

### Monitoring Workflow

```mermaid
flowchart TD
    A[Start Health Monitor] --> B[Read Thresholds]
    B --> C[Collect Resource Metrics]
    C --> D{Threshold Exceeded?}
    D -->|Yes| E[Generate Warning]
    D -->|No| F[Record Normal Usage]
    E --> G[Collect Process Information]
    F --> G
    G --> H[Write Timestamped Logs]
    H --> I[Complete Health Check]
```

### Default Thresholds

| Environment Variable | Default |
|---|---:|
| CPU_THRESHOLD | 80% |
| MEMORY_THRESHOLD | 80% |
| DISK_THRESHOLD | 85% |
| PROCESS_THRESHOLD | 200 processes |

### Install Dependencies

For a native Linux environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
```

### Execute the Script

```bash
python3 scripts/system_health.py
```

### Run Through Docker

From the repository root in PowerShell:

```powershell
docker run --rm -v "${PWD}/scripts:/app" -w /app python:3.13-slim sh -c "pip install -q -r requirements.txt && python system_health.py"
```

### Monitoring Output

![System Health Monitor](docs/screenshots/system-health.png)

### Test Threshold Alerts

Thresholds can be overridden through environment variables.

The following command temporarily lowers the thresholds to demonstrate warning generation:

```powershell
docker run --rm -e CPU_THRESHOLD=0 -e MEMORY_THRESHOLD=0 -e DISK_THRESHOLD=0 -e PROCESS_THRESHOLD=1 -v "${PWD}/scripts:/app" -w /app python:3.13-slim sh -c "pip install -q -r requirements.txt && python system_health.py"
```

![System Health Alerts](docs/screenshots/health-alerts.png)

### Alert Test Results

| Resource | Test Threshold | Result |
|---|---:|---|
| CPU | 0% | Warning generated |
| Memory | 0% | Warning generated |
| Disk | 0% | Warning generated |
| Process count | 1 | Warning generated |

### Log Location

```text
scripts/logs/system_health.log
```

Each execution appends timestamped results to the log file.

The script executes one monitoring cycle per invocation. Periodic execution can be configured using Linux cron.

When executed inside Docker, the reported metrics depend on the resources and processes visible to the container. Native Linux execution is recommended for monitoring a complete Linux host.

---

## Web Server Log Analyzer

### Objective

Analyze Apache and Nginx-style access logs to identify request patterns, frequently accessed pages and HTTP errors.

### Features

- Total HTTP request count.
- Unique IP address count.
- HTTP status code distribution.
- HTTP 404 error analysis.
- Most requested pages.
- Top requesting IP addresses.
- HTTP request method distribution.
- Malformed log entry handling.
- Custom input file support.
- Automatic text report generation.

### Python Modules

| Module | Purpose |
|---|---|
| re | Log pattern matching |
| argparse | Command-line arguments |
| collections.Counter | Frequency analysis |
| pathlib | File handling |
| datetime | Report timestamps |

The log analyzer uses Python's standard library.

### Execution

A synthetic sample access log is included for reproducible testing.

[View Sample Access Log](scripts/logs/access.log)

Run locally:

```bash
python3 scripts/log_analyzer.py
```

Run using Docker from PowerShell:

```powershell
docker run --rm -v "${PWD}/scripts:/app" -w /app python:3.13-slim python log_analyzer.py
```

### Analyze a Custom Log File

```bash
python3 scripts/log_analyzer.py /path/to/access.log
```

### Analysis Report

![Web Server Log Analysis](docs/screenshots/log-analysis.png)

### Sample Test Results

| Metric | Result |
|---|---:|
| Total requests | 15 |
| Unique IP addresses | 6 |
| HTTP 200 responses | 10 |
| HTTP 403 responses | 1 |
| HTTP 404 responses | 3 |
| HTTP 500 responses | 1 |
| GET requests | 14 |
| POST requests | 1 |
| Invalid entries in sample | 0 |

### HTTP Status Code Distribution

| Status Code | Count | Percentage |
|---|---:|---:|
| 200 OK | 10 | 66.67% |
| 403 Forbidden | 1 | 6.67% |
| 404 Not Found | 3 | 20.00% |
| 500 Internal Server Error | 1 | 6.67% |

Percentages are rounded to two decimal places.

### Most Requested Pages

| Page | Requests |
|---|---:|
| /index.html | 5 |
| /about | 2 |
| /missing | 2 |
| /contact | 2 |
| /admin | 1 |

### Top Requesting IP Addresses

| IP Address | Requests |
|---|---:|
| 192.168.1.10 | 6 |
| 192.168.1.11 | 3 |
| 192.168.1.12 | 2 |
| 192.168.1.13 | 2 |
| 192.168.1.14 | 1 |

### Error Handling

The analyzer was tested with missing files and malformed log entries.

| Test Scenario | Observed Behavior |
|---|---|
| Valid sample file | 15 requests processed |
| Missing file | Error message returned |
| Two malformed lines | Both invalid entries detected |
| Mixed valid and invalid entries | Valid requests processed successfully |

### Generated Report

```text
scripts/logs/analysis_report.txt
```

The report is regenerated whenever the analyzer executes.

---

## Testing and Validation

The following checks were performed during implementation.

| Category | Test | Result |
|---|---|---|
| Docker | Image build | ✅ Passed |
| Docker | Container execution | ✅ Passed |
| Application | HTTP 200 response | ✅ Passed |
| Kubernetes | Manifest validation | ✅ Passed |
| Kubernetes | Two available replicas | ✅ Passed |
| Kubernetes | Service endpoint discovery | ✅ Passed |
| Kubernetes | Pod replacement | ✅ Passed |
| Kubernetes | Rolling update | ✅ Passed |
| CI | Bash syntax validation | ✅ Passed |
| CI | Application smoke test | ✅ Passed |
| CI | Docker image publishing | ✅ Passed |
| CD | Artifact download | ✅ Passed |
| CD | Kind image import | ✅ Passed |
| CD | Automated deployment | ✅ Passed |
| CD | Deployed image verification | ✅ Passed |
| TLS | Certificate validation | ✅ Passed |
| TLS | HTTPS application response | ✅ Passed |
| Python | Resource monitoring | ✅ Passed |
| Python | Threshold alerts | ✅ Passed |
| Python | Persistent logging | ✅ Passed |
| Python | Log analysis accuracy | ✅ Passed |
| Python | Missing file handling | ✅ Passed |
| Python | Malformed entry handling | ✅ Passed |

The Kubernetes, TLS and Python checks were performed in the local assessment environment. The GitHub Actions workflow automates the application build, smoke test and deployment checks.

---

## Security Practices

The following controls were implemented throughout the project.

### Container Security

- Non-root application execution.
- Dedicated application user.
- Minimal Debian base image.
- Explicit application file permissions.

### Kubernetes Security

- Non-root security context.
- Privilege escalation disabled.
- Linux capabilities dropped.
- RuntimeDefault seccomp profile.
- Automatic service account token mounting disabled.
- CPU and memory limits.
- TLS certificate management through Kubernetes Secrets.

### CI/CD Security

### Deployment Security and Public Repository Access

The automated Kubernetes deployment was implemented and successfully
tested using a self-hosted Windows runner connected to a local Kind cluster.

After successful deployment verification, the self-hosted runner was
removed before making the repository public for assessment review.

The deployment job includes the following security condition:

```yaml
if: github.ref == 'refs/heads/main' && github.event.repository.private
```

This prevents the deployment job from executing in a public repository.

- Continuous Integration (CI) remains enabled.
- Continuous Deployment (CD) is retained for private repository environments
  with a configured self-hosted runner.
- Successful deployment evidence is available in the screenshots section.

- GitHub-provided authentication token.
- Job-level permissions.
- Commit-specific image tags.
- Private repository deployment condition.
- Explicit Kubernetes context selection.
- Deployment concurrency control.
- Short-lived workflow artifacts.

### Source Control Security

- Private keys excluded from Git.
- Environment files excluded from Git.
- Generated logs excluded from Git.
- Runner credentials stored outside the repository.

---

## Challenges and Solutions

### 1. Intermittent HTTP Connection Resets

**Challenge**

The original Netcat-based application experienced intermittent browser timeouts and Kubernetes readiness probe failures.

**Solution**

Replaced Netcat with Socat and improved HTTP response handling. Added concurrent connection processing, response headers and connection timeouts.

**Result**

Browser requests and subsequent Kubernetes deployment verification completed successfully.

### 2. Docker Image Availability Inside Kind

**Challenge**

Locally built Docker images were unavailable inside the Kind node until explicitly imported.

**Solution**

Imported local images using `kind load docker-image` and configured the deployment with `imagePullPolicy: IfNotPresent`.

### 3. Automated Deployment to a Local Cluster

**Challenge**

The GitHub-hosted runner could not directly access the local Kubernetes API.

**Solution**

Configured a Windows self-hosted runner with access to Docker and the local Kind cluster.

### 4. Private Container Registry Authentication

**Challenge**

The initial CD implementation encountered a registry authentication denial when attempting to pull the private image.

**Solution**

Retained GHCR image publishing and transferred the tested image to the deployment job through GitHub Actions artifacts.

The deployment job imports the archive into Kind using:

```powershell
kind load image-archive wisecow.tar --name accuknox
```

**Result**

The automated deployment completed successfully without requiring a separate registry login on the self-hosted runner.

### 5. Local HTTPS Configuration

**Challenge**

The local Kubernetes environment required HTTPS access without a public domain or external cloud load balancer.

**Solution**

Configured Traefik, a self-signed certificate, Kubernetes TLS Secret and hostname-based Ingress routing.

Certificate verification was tested using curl with explicit certificate trust and local hostname resolution.

---

## Limitations

- The environment uses a single-node Kind cluster.
- Application availability depends on the local Docker environment.
- The CD runner must be online to receive deployment jobs.
- The CD workflow updates an existing Kubernetes deployment.
- TLS uses a locally generated self-signed certificate.
- The current HTTPS implementation terminates TLS at the Ingress controller.
- Python resource monitoring runs one cycle per execution.
- The included access logs contain synthetic test data.

---

## Future Improvements

- Deploy the application to Amazon EKS.
- Provision infrastructure using Terraform.
- Add Prometheus and Grafana monitoring.
- Integrate container image vulnerability scanning.
- Implement automated certificate renewal using cert-manager.
- Add Horizontal Pod Autoscaling.
- Introduce automated Python unit tests in GitHub Actions.
- Implement automated deployment rollback on failed health verification.

---

## References

- [Original Wisecow Application](https://github.com/nyrahul/wisecow)
- [Docker Documentation](https://docs.docker.com/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Kind Documentation](https://kind.sigs.k8s.io/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Traefik Documentation](https://doc.traefik.io/traefik/)
- [Helm Documentation](https://helm.sh/docs/)
- [Python psutil Documentation](https://psutil.readthedocs.io/)

---

## License and Attribution

This project is based on the original Wisecow application developed by [nyrahul](https://github.com/nyrahul/wisecow).

The original application has been adapted for this assessment with improvements to HTTP handling, containerization, Kubernetes deployment, automation and TLS configuration.

The original README is preserved in [UPSTREAM_README.md](docs/UPSTREAM_README.md).

The upstream Apache License 2.0 is retained in the [LICENSE](LICENSE) file.

---

## Author

**Veekshith Poojary**

AWS Developer | Cloud Computing | DevOps

- GitHub: [veekshithpoojary81-stack](https://github.com/veekshithpoojary81-stack)
- Project: [AccuKnox DevOps Assessment](https://github.com/veekshithpoojary81-stack/AccuKnox-DevOps-Assessment)