# Evaluation datasets

The repository ships framework-neutral cases rather than claiming one model/runtime score.

- `routing.jsonl` — direct activation and non-activation cases.
- `routing_conflicts.jsonl` — intentionally confusable pairs; every declared routing boundary is tested in both directions.
- `composition.jsonl` — tasks where more than one skill applies and order matters.

## Runtime routing score

Export model/runtime predictions as JSONL:

```json
{"id":"route-001","predicted":"agent-workflow-router"}
```

Then run:

```bash
python scripts/score_routing.py predictions.jsonl
```

A repository release can guarantee that the cases and composition contracts are internally valid. It cannot honestly guarantee identical routing accuracy across every client/model: clients differ in how descriptions are surfaced and models differ in routing behavior. Run the suite against the weakest model/runtime you plan to support and keep the prediction file as release evidence when routing accuracy matters.
