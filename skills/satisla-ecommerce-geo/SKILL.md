---
name: satisla-ecommerce-geo
description: Optimize e-commerce product and category pages for Google AI Overviews, AI Mode (Query Fan-Out), structured JSON-LD (Product, Offer, FAQPage), and llms.txt discovery.
---

# E-Commerce GEO (Generative Engine Optimization) Guide

Use this skill when auditing or improving an e-commerce store's visibility in Google AI Overviews, AI Mode, ChatGPT Search, and Perplexity.

## 5 Non-Negotiable Rules

1. **Indexability & Snippets First:** Ensure `<meta name="robots" content="index, follow" />` and zero `nosnippet` directives. Pages blocked from snippets cannot be cited in AI answers.
2. **Answer Query Fan-Out Sub-Questions in Plain Text:** AI search splits buyer queries into sub-questions (availability, exact dimensions, compatibility, shipping time, return policy). Put all critical specs and FAQs in **plain SSR HTML text** — never trapped inside images or PDFs.
3. **1:1 `FAQPage` + `Product` JSON-LD:** Every question/answer emitted in `FAQPage` JSON-LD must match visible plain text on the product page.
4. **Honest `lastmod` Dates:** Never bump sitemap `<lastmod>` timestamps unless product content, pricing, or specs genuinely changed.
5. **Publish `/llms.txt` & Clean Sitemaps:** Expose `/llms.txt`, `/sitemap.xml`, `/products.xml`, and `/collections.xml` with canonical HTTPS URLs.
