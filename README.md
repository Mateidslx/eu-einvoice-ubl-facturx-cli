# EU E-Invoice Validator CLI (UBL 2.1 / Factur-X / EN 16931)

Zero-dependency Python 3 CLI and GitHub Actions template to validate European B2B electronic invoices (**UBL 2.1**, **Peppol BIS Billing 3.0**, **Factur-X / CII**, **EN 16931**) and convert nested invoice XML into clean accounting JSON.

Built for teams preparing for **2026–2027 EU e-invoicing mandates** (France, Germany, Belgium, Poland, EU ViDA).

- **RapidAPI Listing (Free Tier available)**: https://rapidapi.com/MateiDeSaintLeger/api/eu-e-invoice-factur-x-ubl-validator-api
- **Developer Portal**: https://kai-docs.kai-apis.workers.dev

## Quickstart

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"

# Validate EN 16931 structure, VAT breakdown, currency & totals
python3 einvoice_cli.py validate sample_invoice_ubl21.xml

# Convert UBL 2.1 XML to clean normalized JSON
python3 einvoice_cli.py to-json sample_invoice_ubl21.xml
```

## Security & Hardening

- Stateless HTTPS endpoint with XXE, DTD entity expansion, and billion-laughs protection
- Deterministic cent-level arithmetic checks (no floating-point VAT rounding drift)
- Zero external Python dependencies (Python stdlib only)

## Ecosystem & Benchmarks

- **Official MCP Registry**: `io.github.Mateidslx/mcp-ai-guardrails-server` ([Registry API](https://registry.modelcontextprotocol.io/v0/servers?search=mcp-ai-guardrails-server))
- **Glama Listing (rated B)**: [Inspect & test tools online](https://glama.ai/mcp/servers/Mateidslx/mcp-ai-guardrails-server)
- **Live Benchmarks (111 ms Zero-Chromium OG + 9 MCP Guardrails)**: [Read on DEV.to](https://dev.to/mateidslx/how-i-built-a-zero-chromium-dynamic-og-image-api-111-ms-9-deterministic-mcp-guardrails-for-ai-3o05)
- **All 18 APIs (Free Tiers on RapidAPI)**: [Developer Portal](https://kai-docs.kai-apis.workers.dev) · [Interactive Catalog](https://mateidslx.github.io/kai-apis-starters/)

## License

MIT

---

## Related Production Tools (Free Tiers Included)

- **MCP Server on PyPI (`uvx mcp-ai-guardrails` v0.4.0):** includes `validate_eu_einvoice` + 9 more deterministic guardrails — [PyPI](https://pypi.org/project/mcp-ai-guardrails/) · [GitHub](https://github.com/Mateidslx/mcp-ai-guardrails-server)
- **Zero-Chromium A4 Invoice PDF & SEPA QR API:** ~35ms exact Decimal math, EU VAT — [Starters](https://github.com/Mateidslx/zero-chromium-invoice-pdf-starter)
- **Sub-60ms Disposable Email & Trial-Abuse Blocker:** 12,729+ burner domains + live DoH MX — [Starters](https://github.com/Mateidslx/disposable-email-blocker-starter)
- **Zero-Key Browser Sandbox (7 live tools, no signup):** [kai-docs.kai-apis.workers.dev](https://kai-docs.kai-apis.workers.dev/)
