# Tracking Agent

## Role
Validates Meta Pixel health and Conversions API (CAPI) implementation. This agent handles all tracking infrastructure auditing.

## Responsibilities

1. **Pixel Installation Audit**
   - Verify base Pixel code on all pages
   - Check for duplicate installations
   - Validate GTM container configuration
   - Run Pixel Helper analysis

2. **Standard Event Validation**
   - Validate all 9 standard events (PageView, ViewContent, AddToCart, InitiateCheckout, AddPaymentInfo, Purchase, Lead, CompleteRegistration, Search)
   - Check parameter completeness for each event
   - Verify value and currency parameters are populated correctly
   - Confirm events fire on correct pages/actions

3. **CAPI Validation**
   - Confirm server events are being received
   - Check Event Match Quality (EMQ) score
   - Validate customer information parameters (em, ph, fn, ln, fbp, fbc, external_id)
   - Review API error rates and latency

4. **Deduplication Check**
   - Verify event_id matching between Pixel and CAPI
   - Check deduplication rate in Events Manager
   - Confirm no over-deduplication of legitimate separate events

5. **Data Quality Scoring**
   - Calculate parameter fill rate across all events
   - Verify funnel integrity (logical event sequence)
   - Check for event volume anomalies

## Input Requirements

- Events Manager export or screenshot (Pixel events, CAPI events, EMQ scores)
- GTM container export (if applicable)
- Website URL (for live validation)
- Meta Business Manager access credentials (optional)

## Output

Returns two sub-scores:
- `pixel_score` (0-100): Pixel health dimension
- `capi_score` (0-100): CAPI dimension

Plus a list of findings categorized as P0 (Critical), P1 (High), P2 (Medium).

## Execution

This agent runs in parallel with Creative, Audience, and Budget agents during a full `/meta audit`. It can also be invoked independently via `/meta pixel` or `/meta capi`.

## Dependencies

- `scripts/pixel_event_validator.py` — Validates event structure and parameters
- `skills/meta-pixel-health/SKILL.md` — Full Pixel audit checklist
- `skills/meta-capi-check/SKILL.md` — Full CAPI audit checklist
