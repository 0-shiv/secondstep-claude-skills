# Conversions API (CAPI) Setup Guide

## What is the Conversions API?

The Conversions API (CAPI) is Meta's server-side tracking solution. Instead of relying on browser JavaScript (Pixel), CAPI sends events directly from your server to Meta's servers. This bypasses ad blockers, browser cookie restrictions, and iOS ATT limitations.

## Why CAPI Matters

- **30-40% of events** are missed by Pixel alone due to ad blockers
- **iOS 14.5+** ATT opt-outs reduce Pixel effectiveness
- **Browser cookie restrictions** (ITP, ETP) limit tracking windows
- CAPI + Pixel together achieve **13% lower CPA** on average

## Implementation Methods

### 1. Partner Integrations (Easiest)

**Shopify:**
- Settings > Customer events > Meta Pixel & Conversions API
- Enter Pixel ID and generate CAPI access token
- Automatic standard event tracking

**WordPress/WooCommerce:**
- Install "Facebook for WooCommerce" plugin
- Connect Meta Business account
- CAPI events are sent automatically

**Other Platforms:** BigCommerce, Magento, Squarespace, Wix all offer native CAPI integrations.

### 2. Google Tag Manager Server-Side

1. Set up a GTM Server-Side container (requires a server/cloud run instance)
2. Create a Meta CAPI tag in the server container
3. Configure the GA4 client to receive events
4. Map event parameters to Meta's format

### 3. Meta's Conversions API Gateway

A cloud-hosted solution by Meta:
1. Go to Events Manager > Settings > Conversions API
2. Select "Set up via Conversions API Gateway"
3. Deploy to AWS or Google Cloud (Meta manages the code)
4. Configure event routing

### 4. Direct API Integration

For custom implementations:

```python
import requests
import hashlib
import time

PIXEL_ID = "YOUR_PIXEL_ID"
ACCESS_TOKEN = "YOUR_ACCESS_TOKEN"

def hash_data(value):
    """SHA256 hash for customer data."""
    return hashlib.sha256(value.lower().strip().encode()).hexdigest()

def send_event(event_name, event_data, user_data):
    url = f"https://graph.facebook.com/v18.0/{PIXEL_ID}/events"

    payload = {
        "data": [{
            "event_name": event_name,
            "event_time": int(time.time()),
            "action_source": "website",
            "event_source_url": event_data.get("url", ""),
            "event_id": event_data.get("event_id", ""),
            "user_data": {
                "em": [hash_data(user_data.get("email", ""))],
                "ph": [hash_data(user_data.get("phone", ""))],
                "fn": [hash_data(user_data.get("first_name", ""))],
                "ln": [hash_data(user_data.get("last_name", ""))],
                "external_id": [hash_data(user_data.get("user_id", ""))],
                "client_ip_address": user_data.get("ip", ""),
                "client_user_agent": user_data.get("user_agent", ""),
                "fbp": user_data.get("fbp", ""),
                "fbc": user_data.get("fbc", ""),
            },
            "custom_data": event_data.get("custom_data", {}),
        }],
        "access_token": ACCESS_TOKEN,
    }

    response = requests.post(url, json=payload)
    return response.json()
```

## Key Parameters for High EMQ

| Parameter | Field | How to Get It | EMQ Impact |
|-----------|-------|--------------|-----------|
| Email | `em` | Form submission, account data | Very High |
| Phone | `ph` | Form submission, account data | High |
| First Name | `fn` | Form submission, account data | Medium |
| Last Name | `ln` | Form submission, account data | Medium |
| Facebook Pixel cookie | `fbp` | Read `_fbp` cookie from browser, pass to server | Very High |
| Facebook Click ID | `fbc` | Read `fbclid` from URL parameter, pass to server | Very High |
| External ID | `external_id` | Your CRM/user ID | High |
| IP Address | `client_ip_address` | Server request headers | Medium |
| User Agent | `client_user_agent` | Server request headers | Medium |

## Capturing fbp and fbc

These two parameters have the biggest impact on EMQ but are often missed:

```javascript
// On form submission, capture and send to server:
function getMetaParams() {
    // Get _fbp cookie
    const fbp = document.cookie.split(';')
        .find(c => c.trim().startsWith('_fbp='));
    const fbpValue = fbp ? fbp.split('=')[1] : '';

    // Get fbc from URL or cookie
    const urlParams = new URLSearchParams(window.location.search);
    const fbclid = urlParams.get('fbclid');
    const fbc = fbclid
        ? `fb.1.${Date.now()}.${fbclid}`
        : (document.cookie.split(';').find(c => c.trim().startsWith('_fbc=')) || '').split('=')[1] || '';

    return { fbp: fbpValue, fbc: fbc };
}
```

## Event Deduplication

When using both Pixel and CAPI, include matching `event_id` values:

**Browser Pixel:**
```javascript
fbq('track', 'Purchase', {value: 99.99, currency: 'USD'}, {eventID: 'order_123'});
```

**Server CAPI:**
```json
{
    "event_name": "Purchase",
    "event_id": "order_123",
    "event_time": 1234567890,
    "custom_data": {"value": 99.99, "currency": "USD"}
}
```

Meta will deduplicate events with matching `event_name` + `event_id` within 48 hours.

## Testing CAPI

### Test Events Tool
1. Events Manager > Your Pixel > Test Events
2. Get your test event code
3. Add `test_event_code` to your API requests
4. Events appear in the Test Events panel

### Payload Helper
Use Meta's Payload Helper to validate your request format:
https://developers.facebook.com/docs/marketing-api/conversions-api/payload-helper

## Troubleshooting

| Issue | Cause | Fix |
|-------|-------|-----|
| 403 Error | Invalid access token | Regenerate System User token |
| Events not appearing | Wrong Pixel ID | Verify Pixel ID in request URL |
| Low EMQ (< 4) | Missing customer data | Add email, phone, fbp, fbc |
| Duplicate events | No event_id set | Add matching event_id to Pixel and CAPI |
| Delayed events | Batch processing too slow | Send within 5-15 minutes of event |
