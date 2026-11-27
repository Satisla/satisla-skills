# Satisla AI Agent Skills

Official AI coding agent skills for building storefronts, ERP integrations, webhooks, and AI-search-optimized e-commerce experiences on **[Satisla](https://satisla.com)**.

Compatible with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and any agent supporting the open `SKILL.md` standard.

## Available Skills

| Skill | Path | Purpose |
|---|---|---|
| `satisla-api-integration` | [`skills/satisla-api-integration/SKILL.md`](./skills/satisla-api-integration/SKILL.md) | Integrate products, orders, stock sync, and webhooks via Satisla Public REST API (`/api/v1`) |
| `satisla-storefront-theme` | [`skills/satisla-storefront-theme/SKILL.md`](./skills/satisla-storefront-theme/SKILL.md) | Build high-converting Next.js App Router + Tailwind + Framer Motion storefronts for Satisla |
| `satisla-ecommerce-geo` | [`skills/satisla-ecommerce-geo/SKILL.md`](./skills/satisla-ecommerce-geo/SKILL.md) | Optimize product & category pages for Google AI Overviews, Query Fan-Out, `FAQPage` JSON-LD, and `llms.txt` |

## Quick Install

```bash
npx skills add satisla/satisla-skills
```

Or clone directly into your agent's skills directory:

```bash
git clone https://github.com/satisla/satisla-skills.git
```

## License

MIT © [Satisla](https://satisla.com)
