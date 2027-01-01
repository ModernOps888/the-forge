# Changelog

All notable changes to The Forge are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.6.3] - 2027-01-01

### Fixed & Hardened
- **Prebuilt Vitalis CLI Discovery & Cold-Compile Bloat Prevention (`forge/compiler.py`)**: Updated `_vtc()`, `_cli_run()`, `type_check()`, and `lex()` to invoke prebuilt `vtc`/`vitalis` binaries directly or fall back deterministically to the sandboxed pure-Python `.sl` compiler/evaluator unless `FORGE_ALLOW_CARGO_RUN=1` is explicitly enabled, eliminating 30-second cold `cargo run` timeouts and multi-gigabyte sibling `target/debug` `.pdb` bloat.
- **Bounded Provenance Chain Rotation (`forge/governance.py`, `.gitignore`)**: Added `max_entries` epoch rotation (`FORGE_MAX_PROVENANCE_ENTRIES=2000` default) archiving full verified chains to `.forge_provenance.archive.json` and starting a fresh genesis-anchored chain to prevent unbounded single-file JSON rewrite growth.
- **Aborted Client Socket Disconnect Guard (`forge_server.py`)**: Handled `(BrokenPipeError, ConnectionAbortedError, ConnectionResetError)` cleanly in `_json_response()` and API handlers so disconnected clients never trigger secondary HTTP 500 write exceptions.
- **Test Configuration & Clean ASCII Punctuation (`pyproject.toml`, `forge/*`)**: Configured `asyncio_default_fixture_loop_scope = "function"` and standardized clean ASCII punctuation across server, CLI, MCP, and governance modules.

## [2.6.2] - 2026-12-21

### Security
- **`.sl` AST Sandbox & `PolicyEngine` Deploy Enforcement**: Hardened pure-Python `.sl` AST node allowlisting, dunder/reflection blocking, and execution step budgets in `forge/compiler.py`, and enforced `PolicyEngine` static checks in `forge/deployer.py` before emitting deployment artifacts.
- **HTTP POST Body & CSRF Hardening (`forge_server.py`)**: Rejected negative and non-integer `Content-Length` headers (`400`), enforced `10 MB` cap with `413`, required `application/json` `Content-Type` on JSON POST routes (`415`), and required top-level JSON object payloads (`400`).
- **MCP JSON-RPC 2.0 Validation (`forge_mcp.py`)**: Added top-level JSON object validation (`-32600`), `params`/`arguments` object validation (`-32602`), silent handling of arbitrary notifications without `id`, and `ping` support.
- **OSV Optional Dependency Floor Remediation (`pyproject.toml`, `requirements.txt`)**: Raised optional dependency floors to OSV-clean releases (`pillow>=13.0.0,<14.0.0`, `pytest>=9.0.3,<10.0.0`, `torch>=2.14.0,<3.0.0`, `faster-whisper>=1.2.1,<2.0.0`, `psutil>=6.1.0,<8.0.0`).
- **Private Vulnerability Reporting & `SECURITY.md`**: Enabled GitHub Private Vulnerability Reporting and added `SECURITY.md`.

### Fixed
- **Cross-Platform Vitalis FFI Discovery (`forge/vitalis_ffi.py`)**: Auto-detected `vitalis.dll`, `libvitalis.so`, and `libvitalis.dylib` across `VITALIS_ROOT` and sibling `./vitalis` or `../vitalis` paths, routing non-scalar `.sl` programs cleanly to the Python sandbox fallback.
- **Server, Fitness, Architecture & Test Isolation**: Resolved VS Code via `shutil.which("code")`, anchored export paths to `PROJECT_ROOT`, synced `docs/ARCHITECTURE.md`, and isolated `pytest` provenance and tools writes into temporary directories (`15/15` test suites passing).

## [2.6.1] - 2026-12-14

### Fixed
- **December 2026 Vendor Alignment**: Aligned vendor model IDs, context windows, and pricing tables, updated Anthropic API headers (`2026-10-21`), added `GEMINI_API_KEY` resolution alongside `GOOGLE_API_KEY`, and cleaned up `pytest` test collection.

## [2.6.0] - 2026-12-14

### Security
- **Dashboard DOM XSS Elimination & Strict CSP**: Replaced `innerHTML`/`outerHTML` sinks in `dashboard/index.html` with DOM node builders and added `Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer` in `forge_server.py`.
- **Loopback Auth-Bootstrap, Exact-Origin CORS & Opt-In Gates**: Restricted `/api/auth-bootstrap` to loopback `Sec-Fetch-Site: same-origin` or exact server `Origin`, disabled `/api/self-improve` and URL scraping by default (`FORGE_ALLOW_SELF_IMPROVE=false`, `FORGE_ENABLE_URL_FETCH=false`), added SSRF IP/DNS checks, and moved `.sl` fallback execution into an isolated `python -I` subprocess.

### Changed
- **December 2026 Frontier Model Horizon**: Updated `forge/providers.py`, `forge/budget.py`, `forge_mcp.py`, and dashboard UI to December 2026 frontier models.

[2.6.3]: https://github.com/ModernOps888/the-forge/compare/v2.6.2...v2.6.3
[2.6.2]: https://github.com/ModernOps888/the-forge/compare/v2.6.1...v2.6.2
[2.6.1]: https://github.com/ModernOps888/the-forge/compare/v2.6.0...v2.6.1
[2.6.0]: https://github.com/ModernOps888/the-forge/compare/v2.5.0...v2.6.0
[2.5.0]: https://github.com/ModernOps888/the-forge/compare/v2.4.0...v2.5.0
[2.4.0]: https://github.com/ModernOps888/the-forge/compare/v2.3.0...v2.4.0
[2.3.0]: https://github.com/ModernOps888/the-forge/releases/tag/v2.3.0
