# Notify Service — Runbook

## NotifySvcHighErrorRate
1. Check the `notify-svc` dashboard.
2. Inspect pod logs for webhook delivery failures.
3. If the upstream webhook is down, retries will fail-open after 3 attempts — verify queue backlog.
4. Roll back if the error rate started after a deploy (see rollback-plan.md).

## NotifySvcLatencyHigh
1. Check p95 latency panel and upstream webhook latency.
2. Scale via HPA (minReplicas 2, maxReplicas 10).
