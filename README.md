# Status Board – Website Uptime Monitoring System

A Python-based website uptime monitoring application built using Docker, Kubernetes, Prometheus and Grafana.

Status Board continuously monitors multiple websites and reports whether they are UP or DOWN. It exposes application metrics for Prometheus and provides a Grafana dashboard for monitoring website availability.

## 1. Project Overview

Status Board is a DevOps capstone project designed to demonstrate application development, containerisation, Kubernetes deployment, monitoring, alerting and incident recovery.

### Project Objectives

- Monitor multiple websites automatically.
- Detect website availability and failures.
- Expose application metrics through a `/metrics` endpoint.
- Containerise the application using Docker.
- Deploy the application on Kubernetes.
- Collect metrics using Prometheus.
- Visualise monitoring data using Grafana.
- Practise incident investigation and recovery.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| PyYAML | YAML configuration |
| Pytest | Automated testing |
| Docker | Containerisation |
| Kubernetes | Container orchestration |
| kind | Local Kubernetes cluster |
| Prometheus | Metrics collection and alerting |
| Grafana | Monitoring dashboards |
| GitHub Actions | CI workflow |
| PowerShell | Development environment |

## 3. Project Architecture

```mermaid
flowchart TD
    A[Monitored Websites] --> B[Status Board Application]
    B --> C[Website Health Checks]
    C --> D[Application Metrics]
    D --> E[Prometheus]
    E --> F[Grafana Dashboard]
    E --> G[Alert Rules]
    H[Docker Image] --> I[Kubernetes Deployment]
    I --> B
    J[ConfigMap] --> B
```

## 4. Project Structure

```text
status-board/
│
├── app/
│   └── app.py
│
├── docs/
│   ├── incident-timeline.txt
│   └── POST-MORTEM.md
│
├── k8s/
│   ├── namespace.yaml
│   ├── configmap.yaml
│   ├── deployment.yaml
│   └── service.yaml
│
├── monitoring/
│   ├── prometheus.yml
│   ├── alert-rules.yml
│   ├── grafana-dashboard