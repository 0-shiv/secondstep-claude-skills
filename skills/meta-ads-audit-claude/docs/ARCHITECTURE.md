# Architecture

## System Overview

The Meta Ads Audit skill follows a modular architecture with a master orchestrator, specialized sub-skills, parallel agents, analysis scripts, and a report generator.

```
┌─────────────────────────────────────────────────────────┐
│                   USER (Claude Code)                     │
│                                                          │
│   /meta audit  /meta pixel  /meta creative  /meta report │
└──────────────────────┬───────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              MASTER ORCHESTRATOR                         │
│              meta-audit/SKILL.md                         │
│                                                          │
│   • Command routing                                      │
│   • Data ingestion & validation                          │
│   • Agent coordination                                   │
│   • Score aggregation                                    │
│   • Report compilation                                   │
└──────────────────────┬───────────────────────────────────┘
                       │
          ┌────────────┼────────────────┐
          │            │                │
          ▼            ▼                ▼
┌─────────────┐ ┌─────────────┐ ┌──────────────┐
│   SKILLS    │ │   AGENTS    │ │   SCRIPTS    │
│   Layer     │ │   Layer     │ │   Layer      │
└─────────────┘ └─────────────┘ └──────────────┘
```

## Layer Details

### 1. Skills Layer (`skills/`)

Each skill is a self-contained SKILL.md file providing deep knowledge and audit checklists for one dimension.

| Skill | File | Responsibility |
|-------|------|---------------|
| Pixel Health | `meta-pixel-health/SKILL.md` | Pixel code, standard events, parameters, dedup |
| CAPI Check | `meta-capi-check/SKILL.md` | Server-side tracking, EMQ, API health |
| Creative Fatigue | `meta-creative-fatigue/SKILL.md` | Frequency analysis, CTR decline, format diversity |
| Audience Overlap | `meta-audience-overlap/SKILL.md` | Overlap matrix, exclusions, funnel segmentation |
| Budget Optimization | `meta-budget-optimization/SKILL.md` | CBO/ABO, learning phase, minimum budgets |
| Advantage+ | `meta-advantage-plus/SKILL.md` | ASC, audience expansion, DCO |
| Ad Copy | `meta-ad-copy/SKILL.md` | Copy quality, hooks, headlines, CTAs |
| Placements | `meta-placements/SKILL.md` | Placement performance, creative fit |
| Report | `meta-report/SKILL.md` | Report template and generation |

### 2. Agents Layer (`agents/`)

Agents are coordination documents that define workflows for multi-step analysis across related skills.

| Agent | File | Skills Coordinated |
|-------|------|--------------------|
| Tracking Agent | `meta-tracking.md` | Pixel Health + CAPI Check |
| Creative Agent | `meta-creative.md` | Creative Fatigue + Ad Copy + Placements |
| Audiences Agent | `meta-audiences.md` | Audience Overlap |
| Performance Agent | `meta-performance.md` | Budget Optimization + Advantage+ |
| Compliance Agent | `meta-compliance.md` | Policy, special categories, data privacy |

### 3. Scripts Layer (`scripts/`)

Python scripts for data analysis and report generation.

| Script | Purpose | Input | Output |
|--------|---------|-------|--------|
| `pixel_auditor.py` | Validate Pixel events and parameters | JSON/CSV | Score + findings |
| `creative_fatigue_detector.py` | Detect fatigued ads via CTR/frequency | CSV/JSON | Fatigue classification |
| `audience_overlap_analyzer.py` | Estimate audience overlap | JSON/CSV | Overlap matrix |
| `generate_meta_report.py` | Generate PDF audit report | JSON | Branded PDF |

## Data Flow

```
  Input Data                Processing              Output
  ─────────               ──────────              ──────

  CSV/JSON Export  ──►  Skills (knowledge)  ──►  Sub-scores (0-100)
                        Agents (workflow)         Findings (P0-P3)
  Events Manager   ──►  Scripts (analysis)  ──►  Recommendations

  Manual Entry     ──►  Orchestrator        ──►  Composite Score
                        (aggregation)             Action Plan
                                                  PDF Report
```

## Scoring Architecture

### Score Calculation Flow

```
Sub-skill audits produce raw scores (0-100)
         │
         ▼
Weighted average formula:
  composite = pixel*0.20 + capi*0.15 + creative*0.20
            + audience*0.15 + budget*0.15 + advantage*0.10
            + compliance*0.05
         │
         ▼
Grade assignment (A+ through F)
         │
         ▼
Report generation with findings ranked by impact
```

### Weight Distribution

| Dimension | Weight | Rationale |
|-----------|--------|-----------|
| Pixel & Tracking | 20% | Foundation — all optimization depends on tracking |
| Creative Health | 20% | Highest performance lever — 62% of results from creative |
| Conversions API | 15% | Critical since iOS 14.5 for signal recovery |
| Audience Strategy | 15% | Self-competition wastes 10-20% of budget |
| Budget & Bidding | 15% | Underfunding = perpetual learning phase |
| Advantage+ Config | 10% | Automation layer — multiplicative effect |
| Compliance | 5% | Binary risk — violations can shut down account |

## Extension Points

The architecture supports extension through:

1. **New Skills**: Add a new `skills/<skill-name>/SKILL.md` directory
2. **New Agents**: Add agent coordination docs to `agents/`
3. **New Scripts**: Add Python analysis scripts to `scripts/`
4. **Custom Benchmarks**: Update benchmark tables in `meta-audit/SKILL.md`
5. **Weight Adjustment**: Modify dimension weights in the orchestrator for different verticals
