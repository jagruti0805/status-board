# Status Board - System Design

## 1. Project Overview

Status Board is a Python-based website uptime monitoring application.
It checks multiple websites at regular intervals and displays their UP or DOWN status.

## 2. Project Goals

- Monitor multiple websites automatically.
- Display website UP and DOWN status.
- Measure response time.
- Provide health and metrics endpoints.
- Run application inside Docker.
- Deploy two replicas on Kubernetes.
- Monitor using Prometheus.
- Visualize metrics using Grafana.
- Generate alerts when a website stays DOWN for 2 minutes.
- Perform incident drills and document failures.

## 3. Architecture

Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions CI
    |
    v
Docker Image
    |
    v
Kubernetes Cluster (kind)
    |
    +---- Pod 1
    |
    +---- Pod 2
    |
    v
Kubernetes Service
    |
    v
Prometheus
    |
    v
Grafana and Alertmanager

## 4. Application Components

### Python Application
- Reads URLs from sites.yaml.
- Checks websites periodically.
- Uses request timeouts.
- Handles connection errors.

### HTTP Endpoints
- / - Main status board.
- /healthz - Application health.
- /metrics - Prometheus metrics.

### Docker
- Lightweight Python image.
- Non-root user.
- Application dependencies.

### Kubernetes
- Namespace: shikhar-lab.
- Two replicas.
- ConfigMap.
- Deployment and Service.
- Readiness and liveness probes.
- Resource requests and limits.

### Monitoring
- Prometheus collects metrics.
- Grafana displays status and response time.
- Alerts trigger after 2 minutes of website downtime.

## 5. Failure Handling

We will test:
1. Wrong Docker image tag.
2. Broken ConfigMap.
3. Deployment scaled to zero replicas.

## 6. Not Doing

- User registration and login.
- Multi-region production monitoring.
- Paid notification services.
- Complex database backend.

## 7. Success Criteria

- Python application runs.
- Automated tests pass.
- Docker image builds.
- Container runs as non-root.
- Kubernetes has two healthy replicas.
- Prometheus collects metrics.
- Grafana dashboard works.
- Alerts work.
- Three failure drills are completed.
- Post-mortem is documented.
