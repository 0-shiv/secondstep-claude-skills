# Meta Pixel Implementation Guide

## What is the Meta Pixel?

The Meta Pixel (formerly Facebook Pixel) is a piece of JavaScript code that you place on your website. It collects data that helps you:

- Track conversions from Meta ads
- Optimize ad delivery to people likely to take action
- Build targeted audiences for future ads
- Remarket to people who have already interacted with your website

## Installation Methods

### Method 1: Direct Code Installation
Place the base Pixel code in the `<head>` section of every page:

```html
<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', 'YOUR_PIXEL_ID');
fbq('track', 'PageView');
</script>
<!-- End Meta Pixel Code -->
```

### Method 2: Google Tag Manager
1. Create a new Custom HTML tag in GTM
2. Paste the Pixel base code
3. Set trigger to "All Pages"
4. For events, create separate tags with specific triggers

### Method 3: Partner Integration
Most e-commerce platforms (Shopify, WooCommerce, BigCommerce) have native Meta Pixel integrations. Use these when available for automatic standard event tracking.

## Standard Events Reference

| Event | Code | When to Fire |
|-------|------|-------------|
| PageView | `fbq('track', 'PageView')` | Every page load (automatic with base code) |
| ViewContent | `fbq('track', 'ViewContent', {content_ids: ['123'], content_type: 'product', value: 29.99, currency: 'USD'})` | Product/content page view |
| AddToCart | `fbq('track', 'AddToCart', {content_ids: ['123'], content_type: 'product', value: 29.99, currency: 'USD'})` | Add to cart button click |
| InitiateCheckout | `fbq('track', 'InitiateCheckout', {value: 59.98, currency: 'USD', num_items: 2})` | Checkout page load |
| Purchase | `fbq('track', 'Purchase', {content_ids: ['123','456'], content_type: 'product', value: 59.98, currency: 'USD'})` | Order confirmation page |
| Lead | `fbq('track', 'Lead', {value: 50.00, currency: 'USD'})` | Form submission |
| CompleteRegistration | `fbq('track', 'CompleteRegistration', {value: 0, currency: 'USD', status: 'complete'})` | Account creation |

## Advanced Matching

Advanced matching sends hashed customer information to improve event matching:

```javascript
fbq('init', 'YOUR_PIXEL_ID', {
  em: 'email@example.com',    // Email
  fn: 'john',                  // First name
  ln: 'doe',                   // Last name
  ph: '1234567890',           // Phone
  external_id: 'user_123',    // Your user ID
  ct: 'new york',             // City
  st: 'ny',                   // State
  zp: '10001',                // Zip
  country: 'us'               // Country
});
```

Meta automatically hashes these values before sending. This significantly improves Event Match Quality (EMQ).

## Event Deduplication

When using both Pixel and CAPI, include an `eventID` to prevent double-counting:

```javascript
fbq('track', 'Purchase', {
  value: 59.98,
  currency: 'USD',
  content_ids: ['123']
}, {eventID: 'order_abc123'});
```

The same `event_id: 'order_abc123'` must be sent in the CAPI request.

## Debugging

### Meta Pixel Helper (Chrome Extension)
- Install from Chrome Web Store
- Navigate to your website
- Click the Pixel Helper icon to see all events firing
- Check for errors, warnings, and parameter completeness

### Test Events (Events Manager)
1. Go to Events Manager > Your Pixel > Test Events
2. Enter your website URL
3. Perform actions on your site
4. Events appear in real-time in the Test Events panel

## Common Mistakes

1. **Duplicate Pixel installations** — Having Pixel in both GTM and hardcoded
2. **Missing value parameter on Purchase** — Prevents ROAS optimization
3. **Wrong currency code** — Must be ISO 4217 (USD, not $)
4. **Firing events on wrong pages** — AddToCart on product page instead of cart action
5. **No advanced matching** — Missing easy EMQ improvement
6. **No event deduplication** — Double-counting when using CAPI

## Resources

- [Meta Pixel Documentation](https://developers.facebook.com/docs/meta-pixel/)
- [Meta Pixel Helper](https://chrome.google.com/webstore/detail/meta-pixel-helper/)
- [Events Manager](https://business.facebook.com/events_manager/)
