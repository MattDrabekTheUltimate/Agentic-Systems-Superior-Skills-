# Human Checkpoint Risk Matrix

Escalate to `approve-before-act` when any single dimension is high, or when multiple medium dimensions combine into material expected harm.

| Dimension | Low | Medium | High |
|---|---|---|---|
| Reversibility | local/read-only | recoverable write | irreversible/destructive |
| External effect | none | limited audience | public/binding/third-party |
| Money/legal | none | bounded internal | purchase, contract, legal/regulatory |
| Data | public | internal | sensitive credentials/regulated data |
| Blast radius | one artifact | team/system slice | broad production/users |
| Uncertainty | verified | some inference | decision can flip on unknowns |
| Authority | explicitly in scope | ambiguous edge | new permissions/scope |

Compound risk matters: two “medium” dimensions can justify approval even when neither is independently high.
