# Architecture

## 3-Layer Design

```
/pmax audit (user command)
    │
    ├── pmax/SKILL.md (orchestrator)
    │       │
    │       ├── Agent: pmax-assets
    │       │     └── pmax-asset-audit, pmax-creative-scoring
    │       ├── Agent: pmax-signals
    │       │     └── pmax-audience-signals, pmax-url-expansion
    │       ├── Agent: pmax-performance
    │       │     └── pmax-budget-split, pmax-listing-groups
    │       └── Agent: pmax-cannibalization
    │             └── pmax-search-cannibalization
    │
    └── Score Aggregation → Report Generation
```

## Scoring Pipeline

1. Each sub-skill scores its dimension (0-100)
2. Weights applied: Assets 25%, Signals 20%, Creative 15%, Cannibalization 15%, Budget 15%, Feed 10%
3. Composite PMax Health Score computed
4. Findings prioritized by severity and impact
