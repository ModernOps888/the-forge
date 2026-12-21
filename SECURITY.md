# Security Policy

## Supported Versions

Only the latest release branch receives security updates. Users running `v2.6.1` or earlier should upgrade to `v2.6.2` or newer.

| Version | Supported |
| ------- | --------- |
| 2.6.2+  | Yes       |
| <= 2.6.1 | No       |

## Reporting a Vulnerability

Please do **not** report undisclosed security vulnerabilities in public GitHub issues, discussions, or pull requests.

Use **GitHub Private Vulnerability Reporting** on this repository:

1. Navigate to [https://github.com/ModernOps888/the-forge/security/advisories/new](https://github.com/ModernOps888/the-forge/security/advisories/new) (or open the **Security** tab and click **Report a vulnerability**).
2. Include the affected Forge version or commit hash, relevant environment variable flags (with API keys redacted), reproduction steps or regression tests, and impact assessment.

We review private advisory submissions promptly, coordinate fixes and regression tests inside the private GitHub Security Advisory workspace, and credit reporters upon publication unless anonymity is requested.

## Security Controls & Deployment Guidance

The Forge enforces the following local and server controls:

- Loopback-only HTTP bind by default (`FORGE_BIND_HOST=127.0.0.1`) with constant-time `FORGE_API_KEY` / `.forge_key` verification (`secrets.compare_digest`) across non-public `/api/*` endpoints
- Same-origin loopback bootstrap validation (`Sec-Fetch-Site` / exact server `Origin`), exact-origin CORS, strict `Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer`
- JSON `Content-Type` enforcement (`415`), negative/oversized `Content-Length` rejection (`400`/`413`), and JSON object validation on API POST bodies
- Subprocess-isolated `.sl` AST interpreter sandbox with node-type allowlisting, banned dunder/reflection attributes, step budgets, and `PolicyEngine` static gates prior to deployment
- `PROJECT_ROOT` path jailing (`_resolve_jailed_path`, `_safe_child_path`) and sensitive-file blocklists (`.env`, `.forge_key`, SSH/API keys)
- Opt-in disabled defaults for shell/terminal launching (`FORGE_ALLOW_SHELL_EXEC=false`), self-modification (`FORGE_ALLOW_SELF_IMPROVE=false`), and SSRF-filtered external URL scraping (`FORGE_ENABLE_URL_FETCH=false`)
