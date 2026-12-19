# Approvals Reference

This skill creates approval packets, not Amazon Ads mutations.

Approval packet rows must include:

- Immutable non-sensitive `action_id`.
- Masked profile and entity handles.
- Action type.
- Current values and proposed values.
- Exact metrics used by the recommendation.
- Rationale with masked identifiers only.
- Preflight required, explicit approval required, readback required, and monitoring required.
- Expiration or stale-approval policy.

Format: `action_id` is `ACTION-` plus a six-digit sequence (for example `ACTION-000001`), each new row has status `APPROVAL_REQUIRED`, and `execution` is `not_in_skill_scope`.

Private execution manifests may contain raw IDs and payloads, but only for a separate approved execution tool. They must be written to ignored private paths and must never appear in public/demo output.

If live state differs from the approved current value, mark `STALE_APPROVAL` and require refreshed preflight and approval.
