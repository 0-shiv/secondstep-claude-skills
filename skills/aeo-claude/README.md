# aeo-claude

**AI search is eating traditional search. This skill optimizes your content to be cited by ChatGPT, Perplexity, Gemini & Claude.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://github.com/0-shiv/aeo-claude)

---

## Why AEO Matters Now

| Metric | Value |
|--------|-------|
| AI-referred traffic conversion | **4.4x higher** than organic search |
| Brand mentions vs backlinks | Brand mentions correlate **3x more** with AI visibility than backlinks |
| GEO services market (2024) | **$850M+** projected to reach **$7.3B by 2031** |
| Marketers investing in GEO/AEO | Only **23%** — massive first-mover advantage |

AI-powered search engines (ChatGPT, Perplexity, Gemini, Claude) don't rank pages — they **cite sources**. Traditional SEO optimizes for link-based algorithms. AEO optimizes your content to be **selected, quoted, and attributed** by large language models.

## How This Differs from geo-seo-claude

| | geo-seo-claude | aeo-claude |
|---|---|---|
| Focus | Auditing AI visibility | **Optimizing content for AI citation** |
| Approach | Check if you appear | **Make you appear more** |
| Output | Visibility reports | **Actionable content rewrites & technical fixes** |
| Scope | Search presence analysis | **Full content + technical + entity optimization** |

`aeo-claude` focuses on the **content optimization side** — making your content more citable and recognizable by AI engines. Not just auditing, but actively optimizing every dimension that influences whether an AI engine picks your content as a source.

## AEO Visibility Score (0-100)

Every audit produces a composite **AEO Visibility Score** across 7 weighted dimensions:

| Dimension | Weight | What It Measures |
|-----------|--------|-----------------|
| Citability | 25% | Self-contained passages, factual density, quotable statements |
| Brand Authority | 20% | Mentions across Reddit, YouTube, Wikipedia, forums, podcasts |
| Content Structure | 20% | Headers, lists, definitions, comparison tables, FAQ sections |
| Technical Access | 15% | AI crawler permissions (GPTBot, ClaudeBot, PerplexityBot, etc.) |
| Entity Recognition | 10% | Knowledge Panel signals, Wikidata, consistent NAP, schema markup |
| Knowledge Graph | 10% | Topic authority clusters, semantic connections, internal linking |

**Score interpretation:**
- **0-30:** Invisible to AI — content is not structured for citation
- **31-50:** Low visibility — some signals present but major gaps
- **51-70:** Moderate — competitive foundation, optimization needed
- **71-85:** Strong — content is regularly cited by AI engines
- **86-100:** Dominant — authoritative source across multiple AI platforms

## Commands

| Command | Description |
|---------|-------------|
| `/aeo audit` | Full AEO audit — runs all dimensions, produces composite score |
| `/aeo citability` | Score content citability: passage length, factual density, quotability |
| `/aeo crawlers` | Check AI crawler access: robots.txt analysis for 11 AI bots |
| `/aeo llmstxt` | Generate an `llms.txt` file for your site |
| `/aeo brands` | Scan brand mentions across YouTube, Reddit, Wikipedia, forums |
| `/aeo entity` | Entity recognition optimization: Knowledge Panel, Wikidata, schema |
| `/aeo structure` | Content structure analysis: headers, lists, definitions, tables |
| `/aeo faq` | FAQ optimization: conversational questions, answer length, clustering |
| `/aeo knowledge` | Knowledge Graph optimization: topic clusters, semantic connections |
| `/aeo report` | Generate full AEO audit report with recommendations |

## Quick Start

### Install

```bash
# Clone into your Claude Code skills directory
git clone https://github.com/0-shiv/aeo-claude.git
cd aeo-claude
chmod +x install.sh && ./install.sh
```

### Usage

```bash
# Full AEO audit of a URL or content file
/aeo audit https://example.com

# Check citability of a specific page
/aeo citability https://example.com/blog/my-article

# Verify AI crawler access
/aeo crawlers https://example.com

# Generate llms.txt
/aeo llmstxt https://example.com

# Full report with all dimensions
/aeo report https://example.com
```

### Python Scripts (standalone)

```bash
# Score content citability
python scripts/citability_scorer.py --url https://example.com/page

# Check crawler access
python scripts/crawler_checker.py --url https://example.com

# Generate llms.txt
python scripts/llmstxt_generator.py --url https://example.com --output llms.txt

# Scan brand mentions
python scripts/brand_mention_scanner.py --brand "Your Brand" --domain example.com
```

## Project Structure

```
aeo-claude/
├── README.md
├── CLAUDE.md                    # Claude Code configuration
├── CONTRIBUTING.md              # Contribution guidelines
├── CHANGELOG.md                 # Version history
├── LICENSE                      # MIT License
├── install.sh                   # Installation script
├── uninstall.sh                 # Uninstallation script
├── requirements.txt             # Python dependencies
├── .gitignore
├── aeo/
│   └── SKILL.md                 # Main skill definition
├── skills/
│   ├── aeo-citability/
│   │   └── SKILL.md
│   ├── aeo-crawlers/
│   │   └── SKILL.md
│   ├── aeo-llmstxt/
│   │   └── SKILL.md
│   ├── aeo-brand-mentions/
│   │   └── SKILL.md
│   ├── aeo-entity-recognition/
│   │   └── SKILL.md
│   ├── aeo-content-structure/
│   │   └── SKILL.md
│   ├── aeo-faq-optimization/
│   │   └── SKILL.md
│   ├── aeo-knowledge-graph/
│   │   └── SKILL.md
│   └── aeo-report/
│       └── SKILL.md
├── agents/
│   ├── citability-agent.md
│   ├── crawler-agent.md
│   ├── brand-authority-agent.md
│   └── full-audit-agent.md
├── scripts/
│   ├── citability_scorer.py
│   ├── crawler_checker.py
│   ├── llmstxt_generator.py
│   └── brand_mention_scanner.py
├── templates/
│   ├── aeo-audit-template.md
│   ├── llmstxt-template.txt
│   ├── citability-report-template.md
│   ├── crawler-report-template.md
│   └── brand-mentions-template.md
├── docs/
│   ├── aeo-fundamentals.md
│   ├── citability-science.md
│   ├── crawler-landscape.md
│   ├── entity-optimization-guide.md
│   └── content-structure-playbook.md
└── assets/
    └── .gitkeep
```

## The Science Behind AEO

### Why AI Engines Cite Certain Content

LLMs select sources based on patterns fundamentally different from traditional search:

1. **Self-contained passages** — AI engines extract 134-167 word passages that make sense without surrounding context
2. **Factual density** — Content with specific numbers, dates, and verifiable claims gets cited more
3. **Clear attribution** — "According to [Source]" patterns make content more trustable
4. **Structured claims** — Definition patterns ("X is Y"), comparison tables, and bulleted lists are easier for LLMs to parse
5. **Entity clarity** — Content about clearly defined entities (businesses, people, concepts) with consistent naming gets recognized

### The AEO Content Formula

```
AI Citation Probability =
  (Passage Self-Containment × 0.30) +
  (Factual Density × 0.25) +
  (Structural Clarity × 0.20) +
  (Source Authority × 0.15) +
  (Entity Recognition × 0.10)
```

## Requirements

- Python 3.9+
- Claude Code CLI
- Internet access (for crawler checks and brand mention scanning)

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))

Built for the [Second Step](https://getsecondstep.com) performance marketing practice.

## License

[MIT](LICENSE) -- Shivendra Rawat, 2026
