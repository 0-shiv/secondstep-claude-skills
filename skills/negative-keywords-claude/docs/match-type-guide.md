# Negative Keyword Match Type Guide

## Quick Reference

| Match Type | Syntax | Blocks | Does NOT Block |
|-----------|--------|--------|----------------|
| Broad | `free` | Any query with "free" anywhere | "freedom", "freely", "freeware" |
| Phrase | `"free trial"` | Any query with "free trial" in order | "trial for free", "free 30 day trial" |
| Exact | `[free crm]` | Only "free crm" exactly | "free crm software", "crm free" |

## Decision Framework

1. Is the word NEVER relevant? → **Broad match negative**
2. Is a specific phrase bad but individual words are fine? → **Phrase match negative**
3. Is ONE specific query bad but all variations are good? → **Exact match negative**

## Common Mistakes

- Using broad when phrase would suffice (over-blocking)
- Forgetting negatives don't match close variants (need "job" AND "jobs")
- Using exact for common waste patterns (blocks only one of many waste queries)
- Not adding plural/singular variations separately

## Escalation Strategy

Start narrow, widen over time:
1. Start with exact match
2. After 2 weeks: if variations also waste → escalate to phrase
3. After 2 more weeks: if all contexts waste → escalate to broad

This minimizes risk of blocking profitable traffic.
