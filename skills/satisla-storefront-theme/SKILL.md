---
name: satisla-storefront-theme
description: Build high-converting, fast Next.js App Router storefront themes and components for Satisla with Tailwind CSS, Framer Motion, and Core Web Vitals best practices.
---

# Satisla Storefront Theme Engineering

Use this skill when building or customizing a Satisla storefront theme.

## Architecture Principles

1. **Server Components by default:** Keep product listing, product detail metadata, JSON-LD, and SEO copy in React Server Components so Googlebot and AI crawlers receive complete HTML on the first byte.
2. **Respect store extensions:** Never hardcode floating WhatsApp widgets, cross-sell cards, or coupon pop-ups inside theme files — always gate them behind the store's active extension flags so merchants can toggle them from `/admin/extensions`.
3. **Stock guards everywhere:** Disable add-to-cart buttons and render a clear `STOKTA YOK` badge whenever `stock <= 0`.
4. **Fast media delivery:** Use compressed WebP/AVIF or high-efficiency JPEG for hero banners, keep video loops under 5 MB, and set explicit aspect ratios (`aspect-[16/9]` desktop, `aspect-[9/16]` mobile) to eliminate CLS.
5. **Zero-friction checkout:** Always rely on `/api/storefront/turkey-locations` (local dataset) for address selectors and `/api/store/commerce-settings` for live shipping thresholds.
