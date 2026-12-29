# Notify Service — Architecture

```
client ──► notify-svc (Flask, 3+ replicas behind Service)
              │
              ├── /health   liveness / startup
              ├── /ready    readiness (drains on SIGTERM)
              ├── /metrics  Prometheus text endpoint (scraped by ServiceMonitor)
              └── POST /api/notify ──► webhook.example.com (timeout 5s, 3 retries, exponential backoff)
```

Deployed as a Helm chart (`deploy/helm/notify-svc`) with PodDisruptionBudget,
HorizontalPodAutoscaler, ServiceMonitor, topology spread constraints,
pod anti-affinity, priority class, and zero-downtime rolling updates
(`maxUnavailable: 0`).
