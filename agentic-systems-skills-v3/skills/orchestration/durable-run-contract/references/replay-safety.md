# Replay Safety Reference

Use this checklist for state-changing steps.

| Question | Required control |
|---|---|
| Can the operation be repeated safely? | Explicit idempotency property or key |
| Can success occur but the response be lost? | Read-after-write reconciliation |
| Can two workers resume the same task? | Lease, compare-and-swap, or equivalent single-owner guard |
| Can a stale approval be replayed? | Bind approval to action ID + arguments + policy version |
| Can state schema change? | Version the durable payload and define migration/fail-closed behavior |
| Can the task outlive authorization? | Re-check authorization on resume and define TTL |

Never infer that an operation is idempotent because its tool name sounds harmless.
