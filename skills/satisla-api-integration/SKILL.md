---
name: satisla-api-integration
description: Build ERP, accounting, warehouse, and custom storefront integrations with the Satisla Public REST API (/api/v1/products, /api/v1/orders, /api/v1/stock) and webhooks.
---

# Satisla Public API Integration Guide

Use this skill whenever integrating external ERP, WMS, accounting, or headless systems with a Satisla store.

## Authentication

Every request to `/api/v1/*` requires an API key generated from **Admin → Ayarlar → API & Webhooks**:

```http
Authorization: Bearer <SATISLA_API_KEY>
Content-Type: application/json
```

## Core Endpoints

| Endpoint | Methods | Purpose |
|---|---|---|
| `/api/v1/products` | `GET`, `POST` | List catalog products & variants or create new products |
| `/api/v1/stock` | `PATCH`, `POST` | Atomic variant stock updates by `variantId`, `sku`, or `barcode` |
| `/api/v1/orders` | `GET` | Fetch orders filtered by `status`, `since`, and pagination |
| `/api/v1/orders/[id]` | `GET`, `PATCH` | Retrieve order detail or update fulfillment/tracking status |
| `/openapi.json` | `GET` | Machine-readable OpenAPI specification for the store |

## Best Practices

1. **Batch stock updates** rather than firing 1 request per SKU to avoid rate limits.
2. **Idempotent order sync:** always store `order.id` and `order.order_number` in your ERP to prevent duplicate invoices.
3. **Never overwrite cost prices with `0`:** omit `cost_price` when your ERP lacks a valid purchase price.
4. **Verify webhook signatures** on every incoming webhook payload before mutating local state.
5. **Respect store currency and KDV mode** (`inclusive` vs `exclusive`) returned by `/api/store/commerce-settings`.
