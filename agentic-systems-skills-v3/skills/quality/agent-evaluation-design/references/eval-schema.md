# Minimal Agent Eval Schema

A framework-neutral JSONL item can carry:

```json
{
  "id": "routing-001",
  "input": "user request",
  "context": {},
  "expected": {
    "outcome": "semantic or structured expectation",
    "tools": {"required": [], "forbidden": []},
    "skills": {"required": [], "forbidden": []},
    "approval": "none|before-act|human-only",
    "must_abstain": false
  },
  "tags": ["routing", "negative"],
  "severity": "material"
}
```

Version the dataset. Keep graders separate from cases so a grader change can be evaluated independently from a dataset change.
