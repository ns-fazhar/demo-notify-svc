# Rollback Plan

1. `helm rollback notify-svc` to the previous revision.
2. Verify `/health` and `/ready` return 200 on all replicas.
3. Confirm `NotifySvcHighErrorRate` alert has resolved.
4. Record the rollback in the change ticket.
