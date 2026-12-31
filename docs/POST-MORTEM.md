# Status Board – Incident Post-Mortem

## 1. Project Information

- **Project:** Status Board – Website Uptime Monitoring and Alerting System
- **Environment:** Kubernetes (kind)
- **Namespace:** shikhar-lab
- **Application:** Python-based Website Monitoring Application
- **Monitoring Tools:** Prometheus and Grafana
- **Date:** 30 December 2026

## 2. Incident Overview

Three controlled incidents were simulated to understand how Kubernetes detects application failures and how DevOps engineers investigate and recover services.

The main objective was to test application recovery, configuration management, Kubernetes Deployment behaviour and monitoring.

The three incidents were:

1. Wrong Container Image
2. Broken ConfigMap
3. Deployment Scaled to Zero Replicas

---

## 3. Incident 1 – Wrong Container Image

### Problem

The Status Board Deployment was intentionally updated with an invalid Docker image tag.

The incorrect image was:

`status-board:wrong-v999`

### Root Cause

The specified Docker image tag was not available in the container image repository.

### Impact

- New application pods entered `ImagePullBackOff` state.
- Kubernetes could not pull the requested image.
- Existing healthy pods continued running during the incident.

### Investigation

The following commands were used:

```powershell
kubectl get pods -n shikhar-lab
kubectl describe pod <pod-name> -n shikhar-lab
kubectl rollout history deployment/status-board -n shikhar-lab
```

The pod events showed `ErrImagePull` and `ImagePullBackOff`.

### Resolution

The previous working Deployment revision was restored using:

```powershell
kubectl rollout undo deployment/status-board -n shikhar-lab
```

### Verification

```powershell
kubectl rollout status deployment/status-board -n shikhar-lab
```

The rollout completed successfully, and the original image was restored:

`status-board:v1`

**Result: Incident 1 successfully recovered and verified.**

---

## 4. Incident 2 – Broken ConfigMap

### Problem

The GitHub monitoring URL inside the Status Board ConfigMap was intentionally changed to an invalid hostname.

### Root Cause

An incorrect website URL was introduced into the application configuration.

### Impact

- The application could not successfully reach the configured invalid hostname.
- GitHub monitoring could report a DOWN status.
- The configuration needed to be restored.

### Investigation

The ConfigMap was inspected using:

```powershell
kubectl get configmap status-board-config -n shikhar-lab -o yaml
```

A backup of the original ConfigMap was created before the incident.

### Resolution

The original monitoring configuration was restored with these websites:

- Google – https://www.google.com
- GitHub – https://github.com
- Python – https://www.python.org

The ConfigMap was updated with the restored configuration.

### Verification

The application metrics endpoint was checked:

```powershell
Invoke-RestMethod http://127.0.0.1:5003/metrics
```

The output confirmed:

- Google: UP
- GitHub: UP
- Python: UP

**Result: Incident 2 successfully recovered and verified.**

---

## 5. Incident 3 – Zero Replicas

### Problem

The Status Board Deployment was intentionally scaled down to zero replicas.

### Root Cause

The desired replica count was manually changed to zero.

### Impact

- All Status Board application pods were terminated.
- The application became unavailable through its Kubernetes Service.
- Prometheus and Grafana continued running.

### Investigation

The following command was used:

```powershell
kubectl get pods -n shikhar-lab
```

The Status Board pods were no longer available.

### Resolution

The Deployment was scaled back to two replicas:

```powershell
kubectl scale deployment/status-board --replicas=2 -n shikhar-lab
```

### Verification

The Deployment rollout was checked:

```powershell
kubectl rollout status deployment/status-board -n shikhar-lab
```

The pods were checked again:

```powershell
kubectl get pods -n shikhar-lab
```

Both Status Board pods returned to the Running state.

The Service endpoints were also verified:

```powershell
kubectl get endpoints status-board -n shikhar-lab
```

**Result: Incident 3 successfully recovered and verified.**

---

## 6. What Went Well

- Kubernetes detected the invalid image through `ImagePullBackOff`.
- Rollback successfully restored the previous working image.
- ConfigMap backup helped preserve the original configuration.
- The original website URLs were restored successfully.
- Kubernetes scaling allowed the application to recover from zero replicas.
- Prometheus and Grafana remained running during the zero-replica incident.
- Application metrics confirmed that all three websites were UP.
- Two Status Board replicas were successfully restored.

---

## 7. What Could Be Improved

- Validate Docker image tags before deployment.
- Validate YAML files before applying Kubernetes configurations.
- Use automated configuration validation in CI.
- Monitor application and Prometheus target health.
- Maintain regular configuration backups.
- Verify application health after every deployment or recovery.
- Improve alert notification and incident response procedures.

---

## 8. Preventive Actions

| Preventive Action | Purpose |
|---|---|
| Docker image validation | Prevent invalid image deployments |
| YAML validation | Catch configuration errors |
| Automated CI pipeline | Test changes before deployment |
| Readiness probes | Prevent traffic from reaching unready pods |
| Liveness probes | Detect unhealthy application containers |
| Resource requests and limits | Manage Kubernetes resource usage |
| Prometheus alert rules | Detect monitoring and application problems |
| Grafana dashboards | Visualize application metrics |
| Configuration backups | Support configuration recovery |
| Post-incident verification | Confirm successful recovery |

---

## 9. Lessons Learned

1. Kubernetes Deployments support rollback to previous working revisions.
2. ConfigMaps separate application configuration from container images.
3. Replica count controls the desired number of application pods.
4. Readiness and liveness probes help Kubernetes manage application health.
5. Prometheus collects application metrics for monitoring.
6. Grafana helps visualize monitoring information through dashboards.
7. Incident recovery must always include verification.
8. A successful deployment does not automatically mean the application is healthy.

---

## 10. Final Verification

After completing all three incident simulations, the following checks were performed.

### Kubernetes Status

- Deployment restored to 2 replicas.
- Both Status Board pods verified Running.
- Status Board Service endpoints available.
- Prometheus pod Running.
- Grafana pod Running.

### Application Metrics

| Website | Final Status |
|---|---|
| Google | UP |
| GitHub | UP |
| Python | UP |

### Monitoring Setup

- Prometheus deployed successfully.
- Three alert rules configured.
- Grafana deployed successfully.
- Prometheus data source connected to Grafana.
- Status Board monitoring dashboard configured.

---

## 11. Final Project Status

| Capstone | Description | Status |
|---|---|---|
| Capstone I | Design | Completed |
| Capstone II | Build and Containerise | Completed |
| Capstone III | Deploy and Monitor | Completed |
| Capstone IV | Incident Drill and Recovery | Completed |

### Conclusion

The Status Board project successfully demonstrated the complete DevOps workflow, from application development and Docker containerisation to Kubernetes deployment, monitoring and incident recovery.

Three controlled incidents were simulated, investigated and recovered successfully.

The final application was restored with two healthy Kubernetes replicas, and the monitoring metrics confirmed that Google, GitHub and Python were UP.

**Overall Result: All four Capstone stages completed successfully.**

**Next Phase: GitHub Upload and Portfolio Preparation.**