# Satisla AI Agent Skills & Storefront Auditor

Official AI coding agent skills, plugin marketplace manifest, MCP configuration, and live storefront GEO/SEO auditor for **[Satisla](https://satisla.com)**.

Compatible with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and any agent supporting the open `SKILL.md` standard.

## What's Included

| Component | Path | Purpose |
|---|---|---|
| Plugin Marketplace | [`.claude-plugin/marketplace.json`](./.claude-plugin/marketplace.json) | 1-command Claude Code / agent plugin installation |
| MCP Bridge Config | [`.mcp.json`](./.mcp.json) | Connects agents to live Satisla stores via `@satisla/mcp` |
| Live Store Auditor | [`scripts/satisla_store_audit.py`](./scripts/satisla_store_audit.py) | Zero-dependency Python preflight checker scoring SEO, GEO (`FAQPage`/`Product` JSON-LD), `/llms.txt`, and security headers out of 100 |
| `satisla-api-integration` | [`skills/satisla-api-integration/SKILL.md`](./skills/satisla-api-integration/SKILL.md) | Integrate products, orders, stock sync, and webhooks via `/api/v1` |
| `satisla-storefront-theme` | [`skills/satisla-storefront-theme/SKILL.md`](./skills/satisla-storefront-theme/SKILL.md) | Build fast Next.js App Router + Tailwind + Framer Motion storefronts |
| `satisla-ecommerce-geo` | [`skills/satisla-ecommerce-geo/SKILL.md`](./skills/satisla-ecommerce-geo/SKILL.md) | Optimize pages for Google AI Overviews, Query Fan-Out, and `llms.txt` |

## Installation

### Claude Code Plugin Marketplace

```text
/plugin marketplace add Satisla/satisla-skills
/plugin install satisla@satisla-skills
```

### Skills CLI (Cursor / Antigravity / Codex)

```bash
npx skills add Satisla/satisla-skills
```

## Run the Live Storefront Auditor

```bash
python3 scripts/satisla_store_audit.py https://terabanyo.com
```

## License

MIT © [Satisla](https://satisla.com)
