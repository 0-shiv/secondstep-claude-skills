# Advantage+ Reference Guide

## What is Advantage+?

Advantage+ is Meta's suite of AI-powered campaign automation tools. It encompasses targeting, creative, placements, and full campaign management. Meta is progressively moving advertisers toward Advantage+ as the default.

## Advantage+ Products

### 1. Advantage+ Shopping Campaigns (ASC)

**What it does:** Fully automated shopping campaigns that combine prospecting and retargeting in one campaign. Meta's AI handles audience selection, creative delivery, and optimization.

**Who should use it:**
- E-commerce advertisers with product catalogs
- Accounts spending $100+/day on shopping campaigns
- Advertisers getting 30+ conversions/week

**Key Settings:**
| Setting | Recommendation | Why |
|---------|---------------|-----|
| Existing Customer Budget Cap | Set to 20-30% | Prevents over-spending on existing customers |
| Customer Definition | Upload customer list | Required for budget cap to work |
| Geographic Targeting | Set to your market | ASC can over-expand geographically |
| Product Catalog | Full, approved catalog | Required for product-level optimization |
| Creative | 5-10 variations | More creative = better AI optimization |

**Common Mistakes:**
- Not setting existing customer budget cap (ASC will spend 50-80% on existing customers)
- Not defining "existing customers" (upload your customer list)
- Judging too early (give ASC at least 2 weeks to learn)
- Not providing enough creative variety

### 2. Advantage+ App Campaigns

**What it does:** Automated app install and app event campaigns.

**Key Features:**
- Automatic audience optimization
- Creative optimization across formats
- Deep link support for post-install engagement
- Optimization for in-app events (not just installs)

### 3. Advantage+ Audience

**What it does:** Replaces traditional interest/behavior targeting with AI-driven audience finding. Your targeting inputs become "suggestions" rather than hard constraints.

**How it works:**
- You provide audience suggestions (interests, demographics)
- Meta uses these as a starting point
- The AI expands beyond your suggestions if it finds better performers
- Some constraints remain hard (age minimum, geo for regulated industries)

**When to use:**
| Scenario | Advantage+ Audience? |
|----------|---------------------|
| Broad e-commerce | Yes |
| Local business (strict geo) | Use with caution |
| Regulated industry | No — use original audiences |
| B2B with narrow ICP | No — expansion dilutes |
| Retargeting | No — audience already defined |

### 4. Advantage+ Creative

**What it does:** Automatically enhances your ads with various optimizations.

**Enhancements Available:**
| Enhancement | Risk | Recommendation |
|------------|------|---------------|
| Standard enhancements (brightness, contrast) | Low | Enable |
| Text optimizations (reorder text fields) | Low | Enable |
| Music (auto-add to video) | Medium | Test, monitor |
| 3D motion (static image animation) | Low | Enable |
| Relevant comments | Low | Enable |
| Image templates | Medium | Test carefully |
| Text generation | Medium | Review outputs |

**How to Control:**
- At ad level: Edit ad > Advantage+ Creative section
- Toggle individual enhancements on/off
- Preview enhanced versions before publishing

### 5. Advantage+ Placements

**What it does:** Automatically distributes your ads across all available Meta placements (Facebook, Instagram, Messenger, Audience Network).

**Recommendation:** Enable for most campaigns. Meta's algorithm is generally good at finding the best placements. Only use manual placements if you have specific brand safety concerns or placement-specific creative.

## Advantage+ Migration Path

For advertisers transitioning from manual to Advantage+:

### Phase 1: Foundation (Week 1-2)
- Enable Advantage+ Placements on existing campaigns
- Enable Advantage+ Creative (text optimization only)
- Upload customer list for existing customer definition

### Phase 2: Testing (Week 3-4)
- Launch one ASC campaign alongside manual campaigns
- Set existing customer cap at 25%
- Provide 5+ creative variations
- Keep manual campaigns running for comparison

### Phase 3: Scaling (Week 5-8)
- If ASC outperforms manual, shift 50% of budget
- Enable Advantage+ Audience on remaining manual campaigns
- Expand Advantage+ Creative features
- Monitor for geo/demo expansion issues

### Phase 4: Optimization (Month 3+)
- Adjust existing customer budget cap based on data
- Refine creative inputs
- Test additional creative formats
- Consider consolidating all shopping into ASC

## Advantage+ Monitoring Checklist

After enabling Advantage+, monitor weekly:

- [ ] **Existing customer spend %** — Is it within your cap?
- [ ] **Geographic distribution** — Ads showing in intended markets only?
- [ ] **Audience expansion** — Are expanded audiences converting?
- [ ] **Creative enhancements** — Do enhanced versions look acceptable?
- [ ] **Placement distribution** — Budget flowing to quality placements?
- [ ] **CPA trend** — Is CPA improving, stable, or worsening?
- [ ] **ROAS trend** — Is return on ad spend meeting targets?

## Advantage+ vs Manual: Decision Framework

| Factor | Choose Advantage+ | Choose Manual |
|--------|-------------------|---------------|
| Budget | > $100/day | < $50/day |
| Conversion volume | 50+/week | < 50/week |
| Audience definition | Broad (most people could buy) | Narrow (specific persona) |
| Creative variety | 5+ variations available | 1-2 creatives only |
| Brand safety needs | Standard | High (regulated, sensitive) |
| Testing needs | Scaling what works | Discovering what works |
| Control needs | Low (trust the algorithm) | High (specific business rules) |

## Resources

- [Meta Advantage+ Documentation](https://www.facebook.com/business/advantage)
- [ASC Best Practices](https://www.facebook.com/business/help/advantage-shopping-campaigns)
- [Advantage+ Creative](https://www.facebook.com/business/help/advantage-plus-creative)
