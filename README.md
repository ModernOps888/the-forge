<div align="center">

# 🔥 The Forge

### Multi-Agent Code Evolution Platform

[![Version](https://img.shields.io/badge/Release-v2.6.2-f97316?style=for-the-badge)](https://github.com/ModernOps888/the-forge/releases/tag/v2.6.2)
[![Tests](https://img.shields.io/badge/Tests-15%2F15_passed-22c55e?style=for-the-badge)](tests/test_forge_comprehensive.py)
[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Vitalis](https://img.shields.io/badge/Powered_by-Vitalis_JIT-b7410e?style=for-the-badge&logo=rust&logoColor=white)](https://github.com/ModernOps888/vitalis)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Multi-Vendor](https://img.shields.io/badge/LLMs-Multi_Vendor-6366f1?style=for-the-badge)](https://openrouter.ai)
[![Cross-Platform](https://img.shields.io/badge/Platform-Win_Linux_Mac-22c55e?style=for-the-badge)](#-compute--hardware)

**Multiple LLMs compete to solve coding challenges.<br>
The Vitalis compiler is the impartial judge.<br>
Evolution breeds the winners into code no single model could write.**

<br>

> **`Claude's elegance × GPT's brute force × Gemini's lateral thinking → native compiled code`**

<br>

![The Forge Dashboard](docs/screenshots/forge-dashboard.png)

</div>

---

## 💡 The Idea

Every AI coding agent generates code. **None of them evolve it.**

The Forge takes solutions from multiple LLMs, compiles them through a real JIT compiler (Vitalis), benchmarks them with statistical rigor, and then **breeds the winners together** (crossover, mutation, selection) for hundreds of generations.

The result: code that's measurably better than any single model wrote.

```
4 LLMs × 1 challenge × 100 generations = code no single model could write
```

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                  8. NATIVE DESKTOP BRIDGE                    │
│  File Explorer · VS Code · PowerShell · Clipboard Sync      │
├─────────────────────────────────────────────────────────────┤
│                  7. GOVERNANCE LAYER                         │
│  SHA-256 provenance · Policy engine · Circuit breaker        │
├─────────────────────────────────────────────────────────────┤
│                  6. MEMORY & SKILLS                          │
│  Working → Episodic → Semantic · Cosine retrieval · Decay    │
├─────────────────────────────────────────────────────────────┤
│                  5. SELF-IMPROVEMENT ENGINE                  │
│  LLM patching · AST validation · Fitness gating · Backup    │
├─────────────────────────────────────────────────────────────┤
│                  4. AGENT FACTORY                            │
│  18 artifact types · 9 languages · Auto-deploy + Marketplace │
├─────────────────────────────────────────────────────────────┤
│                  3. EVOLUTION LAYER                          │
│  KLS Stochastic Localization · Boltzmann · UCB · Lévy flight │
├─────────────────────────────────────────────────────────────┤
│                  2. COMPILER LAYER (Vitalis)                 │
│  Lex → Parse → Type-check → Lint → Capability → JIT → Exec  │
├─────────────────────────────────────────────────────────────┤
│                  1. ORCHESTRATION LAYER                      │
│  Multi-LLM dispatch · Budget tracking · Cost observability   │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

| Tool | Version | Purpose |
|------|---------|---------|
| **Python** | 3.12+ | Orchestration engine |
| **API Key** | Any vendor | At least one: OpenRouter, Anthropic, OpenAI, Google, or DeepSeek |
| **Ollama** *(optional)* | Latest | Local GPU/CPU inference (qwen, llama, etc.) |
| **Vitalis** *(optional)* | v1333 | JIT compilation backend (falls back to Python) |

### Install & Run

```bash
# Clone The Forge
git clone https://github.com/ModernOps888/the-forge.git
cd the-forge

# Install dependencies (minimal, mostly stdlib)
pip install -r requirements.txt

# Set at least one API key (see .env.example for all options)
# Windows PowerShell:
$env:OPENROUTER_API_KEY = "sk-or-v1-your-key-here"
# Or use direct vendor keys for lower latency:
$env:ANTHROPIC_API_KEY = "sk-ant-..."
$env:OPENAI_API_KEY = "sk-..."

# Linux/macOS:
export OPENROUTER_API_KEY="sk-or-v1-your-key-here"

# Launch the server + dashboard
python forge_server.py

# Open dashboard
# → http://localhost:8777
```

On first run the server generates a random API key and stores it in `.forge_key`
(git-ignored, `0600` on POSIX). The dashboard fetches it automatically over loopback; you only
need it yourself for direct `curl`/CLI access. See [🔐 Security](#-security) below.

### CLI Usage

```bash
# Run a demo tournament (mock providers, no API keys needed)
python forge_cli.py demo --generations 5 --population 10

# Compile a .sl snippet through Vitalis
python forge_cli.py compile "fn main() -> i64 { 42 }"

# Type-check without executing
python forge_cli.py check "fn main() -> i64 { 42 }"

# Run a full tournament from a challenge file
python forge_cli.py arena --challenge challenges/sort_integers.json --generations 20

# Interactive chat with any model
python forge_cli.py chat --model claude

# Multi-agent research (all models answer, then synthesize)
python forge_cli.py consensus "Best practices for Rust error handling"

# Build an artifact (4 models compete)
python forge_cli.py build "Build a GitHub webhook receiver with HMAC verification"

# Orchestrate a complex task
python forge_cli.py orchestrate "Design a microservice architecture for a payment gateway"
```

---

## 🏭 Agent Factory

The Factory is the core build engine. Tell it what to build, and 4 models compete to write the best implementation.

```python
from forge import factory_build

result = factory_build(
    description="Build a GitHub MCP server with PR review and issue triage tools",
    artifact_type="mcp_server",  # or "auto" to detect
)

print(result.leaderboard())
# Winner is auto-saved with all deployment config
```

### Supported Artifact Types

| Type | Language | What It Generates |
|------|----------|-------------------|
| `agent` | Python | Autonomous agent with tools, memory, multi-step reasoning |
| `mcp_server` | Python | MCP server with JSON-RPC, tool schemas, stdio transport |
| `api` | Python | FastAPI REST API with Pydantic models, CORS, OpenAPI docs |
| `cli` | Python | CLI tool with argparse, rich output, config management |
| `pipeline` | Python | Data pipeline with transform stages, validation, sinks |
| `integration` | Python | Third-party connector (Slack, GitHub, Notion) |
| `sdk` | Python | Client library with retries, auth, pagination |
| `webhook` | Python | Webhook receiver with HMAC verification, retry queue |
| `rust_lib` | Rust | Library crate with error types, tests, Cargo.toml |
| `go_service` | Go | Microservice with handlers, middleware, graceful shutdown |
| `react_app` | TypeScript | React/Next.js component with hooks, CSS, accessibility |
| `terraform` | HCL | IaC module with variables, outputs, remote state |
| `workflow` | YAML | GitHub Actions CI/CD workflow |
| `extension` | TypeScript | VS Code extension with package.json, tsconfig |
| `docker` | Dockerfile | Dockerfile + docker-compose.yml |
| `skill` | Vitalis .sl | Native JIT-compiled hot-path function |
| `full_project` | Python | Single-module production Python project scaffold with run/service wiring |
| `lean4_proof` | Lean 4 | Lean 4 proof project scaffold with structural syntax check (run `lake`/`lean` locally for kernel verification) |

### Scoring Pipeline

```
LLM Generation (4 models)
        ↓
Vitalis Heuristic Scoring (sub-µs, native Rust)
  • Line count, import density, error handling, complexity
        ↓
LLM Semantic Scoring (Gemini, cheapest model)
  • Correctness, completeness, security, quality, production-readiness
        ↓
Final Score = 40% LLM + 60% Heuristic
  (We trust math over LLM self-evaluation)
        ↓
Winner saved + auto-deployed with config files
```

### Auto-Deployment

Every artifact type gets full deployment wiring:

| Type | Generated Files |
|------|----------------|
| `mcp_server` | `server.py`, `mcp.json` (Cursor), `vscode-mcp-snippet.json`, `README.md` |
| `api` | `main.py`, `requirements.txt`, `Dockerfile`, `docker-compose.yml`, `.env.example` |
| `cli` | `tool.py`, `pyproject.toml`, `run.sh` |
| `agent` | `agent.py`, `requirements.txt`, `run.sh`, `agent.service` (systemd) |
| `rust_lib` | `src/lib.rs`, `Cargo.toml` |
| `go_service` | `main.go`, `go.mod`, `Makefile`, `Dockerfile` |
| `react_app` | `Component.tsx`, `package.json` |
| `terraform` | `main.tf`, `backend.tf`, `terraform.tfvars.example` |
| `full_project` | `agent.py`, `requirements.txt`, `run.sh`, `agent.service`, `.env.example` |
| `lean4_proof` | `Proof.lean`, `lakefile.lean`, `lean-toolchain`, `README.md` (structural check; run `lake build` for kernel verification) |

---

## 🧬 Evolution Engine

Not a basic genetic algorithm. This is research-grade evolutionary computation powered by native Rust hotpaths and **KLS Stochastic Localization**.

### Selection Algorithms

| Algorithm | Purpose |
|-----------|---------|
| **KLS Stochastic Localization Tilt Selection** | Continuous measure-tilting (`stochastic_localization_select`) over isotropic 64D n-gram embeddings with dimension-free $O(1)$ KLS/Poincaré spectral mixing (Song & Zhang 2026) |
| **Multi-Trajectory Dead-End Pruning** | Eliminates stagnant lineages lagging the Pareto front and supports human-director trajectory steering (`director_hook`) |
| **Boltzmann (Softmax) Selection** | Temperature-controlled exploration/exploitation. T→0 = greedy, T→∞ = random |
| **Bayesian UCB1** | Multi-armed bandit that explores under-tested solutions more |
| **Elite Passthrough** | Top N individuals survive unchanged |
| **Quantum-Inspired Annealing** | Probabilistically accept worse solutions to escape local optima |

### Crossover Operators

| Operator | What It Does |
|----------|-------------|
| **Uniform Crossover** | For each line, randomly pick from parent A or B |
| **Single-Point Crossover** | Swap tails at a random body line |
| **AST-Aware Crossover** | Swap entire brace-depth blocks between parents (prevents syntax breaks) |

### Mutation Operators

| Operator | What It Does |
|----------|-------------|
| **Swap Lines** | Swap two adjacent body lines |
| **Insert Guard** | Add an early-return guard clause |
| **Change Constant** | Alter a numeric literal by a Lévy-flight step |
| **Add Comment** | Inject a descriptive comment (drives novelty score) |
| **Rename Variable** | Rename a variable for code distance |

### The 6 Fitness Dimensions

| Dimension | Weight | Source |
|---|---|---|
| **Correctness** | 30% | Test case pass rate |
| **Performance** | 25% | Relative execution speed, algorithmic complexity |
| **Code Quality** | 15% | Structure, naming, documentation, type hints |
| **Robustness** | 15% | Error handling, input validation, edge cases |
| **Efficiency** | 10% | Memory patterns, allocations, streaming |
| **Novelty** | 5% | Code distance from population (prevents convergence) |

---

## 🔒 The 7 Compiler Gates

Every submission passes through 7 gates before being scored:

```
Source → LEX → PARSE → TYPE CHECK → LINT → CAPABILITY → COMPILE → EXECUTE
          ↓      ↓         ↓          ↓        ↓          ↓         ↓
        Reject  Reject   Reject    Score    Reject     Reject    Score
```

If any gate fails, the submission is eliminated. The compiler is the impartial judge: it doesn't care which LLM wrote the code.

---

## 🧠 Three-Tier Memory

```
┌──────────────────────────────────────────┐
│  Tier 1: WORKING MEMORY (in-RAM)         │
│  Per-session, cosine dedup via Vitalis    │
│  Max 30 entries, importance-weighted      │
├──────────────────────────────────────────┤
│  Tier 2: EPISODIC MEMORY (JSON on disk)  │
│  EMA importance decay, 500 entry limit    │
│  Automatic eviction of low-importance     │
├──────────────────────────────────────────┤
│  Tier 3: SEMANTIC (Skills + Instructions)│
│  Injected into system prompts            │
│  Boltzmann-selected based on query match │
└──────────────────────────────────────────┘
```

**Skills** are context-aware prompt injections. When you ask about debugging, the debugging skill activates and enriches the system prompt. Skills have fitness scores that update via adaptive fitness scoring.

**Instructions** are standing orders (e.g., "Be concise", "Use type hints") that persist across sessions.

---

## 🛡️ Self-Improvement Engine

The Forge can modify its own source code:

```
User instruction → LLM generates line-range patches
                          ↓
                    JSON repair layer
                          ↓
                    AST syntax validation (Python)
                          ↓
              ┌─── Fitness Gate ───┐
              │  Baseline score    │
              │  Mutant score      │
              │  Regression? BLOCK │
              │  Below floor? BLOCK│
              └────────────────────┘
                          ↓
                    Auto-backup (.bak)
                          ↓
                    Overwrite + hot-swap
```

**Safety layers:**
1. JSON repair (fix truncated LLM output)
2. AST dry-run before overwrite
3. 6-dimensional fitness scoring (**no regressions allowed**)
4. Quality floor (30/100 minimum)
5. Auto-backup before every write
6. Hot-swap only when patching the server itself

---

## 🔐 Security

The Forge's HTTP server can spend money, read/write files, and (if you opt in)
run shell commands. It's hardened as follows:

| Control | Behavior |
|---|---|
| **Auth** | Every `/api/*` route (except `/api/health`) requires an `X-Forge-Key` header (or `Authorization: Bearer <key>`). Set `FORGE_API_KEY` yourself, or let the server auto-generate one into `.forge_key` on first run (git-ignored, `0600` on POSIX). `/api/auth-bootstrap` requires loopback and `Sec-Fetch-Site: same-origin` (or exact server `Origin`). |
| **Bind address** | Defaults to `127.0.0.1` (loopback-only). Set `FORGE_BIND_HOST=0.0.0.0` only if you deliberately want LAN/remote access. |
| **CORS & Headers** | `Access-Control-Allow-Origin` is locked to the exact server origin only. All HTML and API responses emit `Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer`. |
| **Shell execution** | The cowork agent loop's `<execute_powershell>` tags and GUI keystroke automation are **disabled by default**. Enable with `FORGE_ALLOW_SHELL_EXEC=true`, and even then every command is checked against the governance `PolicyEngine` (including a dedicated PowerShell/shell denylist) before it runs. |
| **Self-improve gate** | `POST /api/self-improve` is **disabled by default** (`FORGE_ALLOW_SELF_IMPROVE=true` opt-in), confined to project files, fitness-gated, and validated by `PolicyEngine.check_patch` before writing or reloading. |
| **URL fetch gate** | URL context scraping (`_inject_url_context`) is **disabled by default** (`FORGE_ENABLE_URL_FETCH=true` opt-in), blocks private/loopback/link-local/credentialed URLs with bounded reads, and proxies matched public URLs through `https://r.jina.ai/<url>` for Markdown extraction. |
| **Path jailing** | Self-improve patch targets, IDE exports (`/api/export`, `/api/cowork`), and generated-artifact deploys are resolved and confined to their target directories with strict identifier sanitization. |
| **Secret files** | `/api/analyze-file` refuses to read files matching common credential patterns (`.env`, `.pem`, `id_rsa`, `.aws/credentials`, etc.). |
| **Budget gate** | Every LLM-calling endpoint checks the cost tracker first and returns `402` once `FORGE_BUDGET_USD` is exhausted, instead of spending past the cap. |
| **Fitness gate (fail-closed)** | If the self-improvement sandbox can't evaluate a patch, the patch is rejected rather than applied. |
| **Governed deploys** | Every artifact from the Agent Factory is audited by the `PolicyEngine` (AST-based dangerous-call and Python introspection detection); `deployer.py` refuses to write artifacts when any blocking policy violation is detected unless `allow_unsafe=True` is explicitly passed. |

**Local-only tool, not a public service.** The Forge is designed to run on your
own machine for your own use. Don't put it on the public internet: the auth
key is a shared secret, not a full identity/authorization system, and features
like self-improvement and shell exec are inherently high-privilege.

## Known Limitations & Security Boundaries

1. **No OS-Level Sandbox in `.sl` Python Fallback:**
   When the native `vitalis` shared library is not configured via `VITALIS_ROOT` / `VITALIS_LIB_PATH`, `.sl` code is AST-checked (blocking imports, dunder/private attribute access, lambdas, and non-allowlisted calls) and executed in a local `python -I` subprocess. `python -I` isolates Python environment variables, not the operating system: it is **not** a container, VM, seccomp profile, or Windows JobObject sandbox. Do not expose `forge_server.py` or `forge_mcp.py` to untrusted networks or untrusted third-party prompts outside an isolated container or VM.
2. **Vitalis Native FFI Requires a Separate Rust Build (`ModernOps888/vitalis`):**
   This repository does not bundle precompiled `vitalis.dll`, `libvitalis.so`, or `libvitalis.dylib` binaries. Without `VITALIS_ROOT` or `VITALIS_LIB_PATH` pointing to a locally built `vitalis` checkout, The Forge runs its built-in pure-Python `.sl` subset interpreter and Python statistical math fallbacks rather than native Cranelift JIT codegen.
3. **Lean 4 Scoring is a Structural Heuristic Unless `lean` is Installed:**
   The `lean4_proof` scorer invokes local `lean` if found on `PATH`; otherwise it runs a static structural syntax heuristic (checking declarations, balanced parentheses, and absence of `sorry`/`admit` placeholders) with capped confidence. Full mathematical proof verification requires running `lake build` or `lean Proof.lean` locally with an installed Lean 4 toolchain.
4. **Evolution Refines Generation 0 Seeds (No De Novo Algorithm Synthesis):**
   Generation 0 queries LLMs (with up to 2 compiler-error reflection retries) to synthesize candidate implementations. Generations `1..N` apply heuristic crossover (line/block swaps) and local mutations (guard insertion, constant perturbation, variable renaming) without further LLM calls, so they refine working seeds rather than inventing new algorithms from scratch.
5. **Opt-In URL Fetching (`r.jina.ai`) & PowerShell Execution Guardrails:**
   - Setting `FORGE_ENABLE_URL_FETCH=true` proxies matched public URLs in prompts through the third-party service `https://r.jina.ai/<url>` for Markdown extraction. Do not paste confidential, pre-signed, or token-bearing URLs when URL fetching is enabled.
   - Setting `FORGE_ALLOW_SHELL_EXEC=true` permits LLM output to execute host PowerShell commands. `PolicyEngine` regex filters act as defense-in-depth guardrails and are not an unbypassable OS shell sandbox.

---

## 🔗 Governance & Provenance

### SHA-256 Provenance Chain

Every action is recorded in a tamper-evident, hash-chained ledger:

```python
entry = ProvenanceEntry(
    timestamp=time.time(),
    event_type="factory_complete",       # submission, compilation, mutation, promotion...
    entity_id="run_a1b2c3d4",
    actor="factory",
    data={"winner_provider": "claude", "score": 87.2},
    parent_hash="previous_entry_sha256",
    entry_hash="sha256(timestamp|type|id|actor|data|parent)",
)
```

Modify any entry → all subsequent hashes invalidate → tamper detected.

### Policy Engine

| Policy | Enforcement |
|--------|-------------|
| No file system access | Compile-time capability check |
| No network access | Compile-time capability check |
| No process execution | Compile-time capability check |
| Budget enforcement | Halt all calls when budget exhausted |
| Type safety | Type-check must pass before JIT |
| Timeout enforcement | Kill execution exceeding limit |
| Regression prevention | Champion must beat current best |
| Novelty threshold | Reject <10% code distance |

### Circuit Breaker

Protects against cascading API failures:
- **Closed** → normal operation
- **Open** → blocks all calls after N consecutive failures
- **Half-open** → allows one test call after cooldown

---

## 💰 Budget & Cost Tracking

Every API call is traced with:

| Metric | Tracked |
|--------|---------|
| Input/output tokens | Per request |
| Cost (USD) | Per request, per provider |
| Latency | Per request (ms) |
| EMA spike detection | Alert on anomalous costs |
| Per-provider breakdown | Who's expensive, who's cheap |
| Budget enforcement | Hard cap with remaining balance |
| Optimization hints | "Switch to Gemini for 3x savings" |

```python
tracker = get_tracker(BudgetConfig(max_budget_usd=50.0))
# Every call auto-records. Dashboard shows real-time spend.
```

---

## 🖥️ Live Dashboard

The Forge ships with a full interactive dashboard at `http://localhost:8777`:

![Chat View with Model Badges](docs/screenshots/forge-chat-view.png)

| Tab | Features |
|-----|----------|
| **Chat** | Multi-model chat with vendor badges (DIRECT/OPENROUTER/LOCAL) |
| **Cowork** | Desktop co-work agent with native OS hooks |
| **Research** | Fan query to multiple models, consensus synthesis |
| **Build** | Agent Factory: 4 models compete, leaderboard scoring |
| **Compile** | Vitalis .sl code compilation & execution |
| **Dashboard** | KPIs, Compute & Platform panel, Vendor Routing matrix |
| **Orchestrate** | Multi-step complex task execution |
| **Evolve** | Self-improvement engine with fitness gating |
| **Trace** | Execution traces + Human-in-the-Loop approvals |
| **Antigravity** | IDE export inbox |

### Dashboard Highlights

- **6 KPI Cards**: Total Cost, Tokens, Requests, Active Vendors, GPU Count, Vitalis Version
- **Compute & Platform Panel**: Detected GPU (name, VRAM bar), OS badge, CPU cores, RAM, compute mode selector
- **Vendor Routing Matrix**: Shows which vendors are ACTIVE/INACTIVE with IDE export targets
- **Real-time telemetry**: CPU%, RAM%, GPU% with VRAM utilization in the top bar

---

## 🐍 Python SDK

```python
from forge import Arena, ArenaConfig, Challenge

# Define a challenge
challenge = Challenge(
    name="Fibonacci",
    description="Compute the nth Fibonacci number",
    function_signature="fn fib(n: i64) -> i64",
)

# Create arena
arena = Arena(config=ArenaConfig(max_generations=50))
arena.register_provider("claude", my_claude_api)
arena.register_provider("gpt", my_gpt_api)

# Run tournament
tournament = arena.run(challenge)

# Get the champion
print(f"Winner: {tournament.champion.fitness.total}")
print(tournament.champion.source_code)
```

### Multi-Agent Research

```python
from forge import multi_agent_research, consensus

# Ask all models the same question
results = multi_agent_research("Best Rust error handling patterns")
# → {"claude": "...", "gpt": "...", "gemini": "...", "deepseek": "..."}

# Or get a synthesized consensus
result = consensus("Compare actor model vs CSP for Go concurrency")
# → {"individual": {...}, "consensus": "merged answer", "cost_usd": 0.003}
```

### Smart Router

```python
from forge import auto_route

# Automatically picks cheapest model that can handle the task
answer = auto_route("What's 2+2?")           # → Gemini Flash (cheapest)
answer = auto_route("Design a payment API")   # → Claude (premium)
```

---

## 🔧 Model Registry & Multi-Vendor Routing

December 2026 frontier and open-weight model matrix:

| Name | Model ID | Tier | Routing |
|------|----------|------|--------|
| `claude-fable` | `anthropic/claude-fable-5-2` | Ultra / Elite | Direct → OpenRouter fallback |
| `claude-mythos` | `anthropic/claude-mythos-5-2` | Ultra / Elite | Direct → OpenRouter fallback |
| `claude-opus` | `anthropic/claude-opus-5-5` | Ultra / Elite | Direct → OpenRouter fallback |
| `gpt` | `openai/gpt-6.3-astra` | Ultra / Elite | Direct → OpenRouter fallback |
| `gpt-astra` | `openai/gpt-6.2-astra` | Ultra / Elite | Direct → OpenRouter fallback |
| `claude` | `anthropic/claude-sonnet-5-5` | Premium | Direct → OpenRouter fallback |
| `gpt-sol` | `openai/gpt-6.2-sol` | Premium | Direct → OpenRouter fallback |
| `gemini` | `google/gemini-4-carbon` | Premium | Direct → OpenRouter fallback |
| `gemini-neon` | `google/gemini-4-neon` | Premium | Direct → OpenRouter fallback |
| `gemini-h2` | `google/gemini-4-hydrogen` | Fast / Economy | Direct → OpenRouter fallback |
| `grok` | `x-ai/grok-4.7` | Premium | Direct (`XAI_API_KEY`) → OpenRouter fallback |
| `deepseek` | `deepseek/deepseek-v4-pro` | Premium | Direct → OpenRouter fallback |
| `claude-haiku` | `anthropic/claude-haiku-5-5` | Fast / Economy | Direct → OpenRouter fallback |
| `gpt-mini` | `openai/gpt-6.1-terra` | Fast / Economy | Direct → OpenRouter fallback |
| `gpt-nano` | `openai/gpt-6-luna` | Fast / Economy | Direct → OpenRouter fallback |
| `gemini-lite` | `google/gemini-3.8-flash` | Fast / Economy | Direct → OpenRouter fallback |
| `llama-4` | `meta-llama/llama-4-maverick` | Fast / Economy | OpenRouter / Ollama |
| `qwen-local` | `qwen2.5-coder:7b` | Local | Ollama (GPU/CPU/Split) |
| `llama-local` | `llama3.2:latest` | Local | Ollama (GPU/CPU/Split) |
| `codellama` | `codellama:7b` | Local | Ollama (GPU/CPU/Split) |
| `mistral-local` | `mistral:latest` | Local | Ollama (GPU/CPU/Split) |
| `phi-local` | `phi3:mini` | Local | Ollama (GPU/CPU/Split) |

> **Note on frontier models:** direct Anthropic calls to the Claude 5.x family omit sampling parameters (`temperature` is rejected with a 400 on these models); steering is prompt-only.

### Smart Routing

The Forge uses a **smart routing** strategy:

1. **Direct vendor key present?** → Call vendor API directly (lowest latency)
2. **No direct key?** → Fall back to OpenRouter (universal relay)
3. **Local model?** → Route to Ollama with hardware-aware `num_gpu`

```
Anthropic key → api.anthropic.com (direct, ~200ms)
No key         → openrouter.ai/api (relay, ~400ms)
qwen-local     → localhost:11434 (Ollama, GPU/CPU)
```

---

## 🖥 Compute & Hardware

The Forge auto-detects available hardware for local inference:

| Platform | GPU Detection | RAM Detection |
|----------|--------------|---------------|
| **Windows** | `nvidia-smi` (NVIDIA) | `GlobalMemoryStatusEx` / `psutil` |
| **Linux** | `nvidia-smi` (NVIDIA), `rocm-smi` (AMD) | `psutil` |
| **macOS** | Apple Silicon (unified memory) | `psutil` |

### Compute Modes (`FORGE_COMPUTE`)

| Mode | Behavior | Use Case |
|------|----------|----------|
| `auto` | Detect GPU, fallback to CPU | Default (works everywhere) |
| `gpu` | Force all layers on GPU | Dedicated GPU machines |
| `cpu` | Force CPU-only (`num_gpu=0`) | No GPU, 16GB+ RAM |
| `split` | Split layers across GPU+CPU | Limited VRAM (4-6GB) |

The dashboard's **Compute & Platform** panel shows detected hardware in real-time:
- GPU name, VRAM total/free with usage bar
- Platform badge (🪟 Windows / 🐧 Linux / 🍎 macOS)
- CPU cores, system RAM with capacity bar
- Active compute mode selector visualization

---

## 📊 Statistical Rigor

The Forge doesn't use vibes. Every comparison uses proper statistics:

- **Welford's algorithm** for numerically stable online mean/variance
- **95% confidence intervals** via Student's t distribution
- **Welch's t-test** for comparing two candidates with unequal variance
- **Cohen's d** effect size measurement
- **MAD-based outlier detection** (modified Z-score)
- **Minimum 30 runs** before declaring significance
- **Pareto front** computation for multi-objective optimization

---

## 📁 Project Structure

```
the-forge/
├── forge/
│   ├── __init__.py           # Package exports (v2.6.2)
│   ├── models.py             # Data models (Challenge, Submission, FitnessScore, etc.)
│   ├── compiler.py           # Vitalis JIT + CLI + isolated subprocess .sl fallback (7 gates)
│   ├── benchmark.py          # Welford stats, Student's t 95% CI, Welch's t-test, MAD outliers
│   ├── evolution.py          # Crossover, mutation, Boltzmann/UCB selection, quantum annealing
│   ├── arena.py              # Multi-LLM tournament orchestrator with provenance & test runner
│   ├── factory.py            # Agent Factory (18 artifact types, 9 languages, auto-deploy)
│   ├── deployer.py           # Policy-governed auto-deployment wiring for all 18 artifact types
│   ├── fitness_engine.py     # 6-dimensional polyglot code scoring (Python/TS/Rust/Go/HCL/YAML/Docker/Lean4/.sl)
│   ├── providers.py          # Smart-routed Direct Vendor + OpenRouter + Ollama LLM providers
│   ├── budget.py             # Thread-safe cost tracking, pre-update EMA spike detection
│   ├── governance.py         # SHA-256 provenance chain, AST + PowerShell policy engine, circuit breaker
│   ├── memory.py             # Thread-safe 3-tier memory (working/episodic/semantic)
│   ├── marketplace.py        # Portable skill & artifact marketplace registry
│   ├── skills.py             # Cryptographic Skill DNA certification from compilation
│   ├── tracer.py             # Bounded execution traces + HITL approval gates
│   ├── replay.py             # Deterministic tournament replay & A/B testing (`run_ab_test`)
│   └── vitalis_ffi.py        # Vitalis Rust FFI bindings
├── tests/
│   ├── test_forge_comprehensive.py # Full 13-part end-to-end verification suite (13/13 verified)
│   └── test_forge.py         # Test runner entry point
├── dashboard/
│   └── index.html            # Full interactive dashboard (single-file, zero external JS deps)
├── challenges/
│   └── sort_integers.json    # Example challenge definition
├── forge_server.py           # ThreadingHTTPServer API server (2,100+ lines)
├── forge_cli.py              # Full CLI entry point (12 subcommands)
├── forge_desktop.py          # Native Windows desktop tray & Explorer context menu bridge
├── forge_mcp.py              # MCP server interface (13 tools over JSON-RPC 2.0 stdio)
├── launch.ps1                # Windows PowerShell launcher
├── requirements.txt          # Minimal dependencies
└── README.md
```

---

## 🔌 API Reference

### REST Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/chat` | Send message to any model |
| `POST` | `/api/research` | Fan query to selected models |
| `POST` | `/api/consensus` | All models + synthesis |
| `POST` | `/api/compile` | Compile .sl code via Vitalis |
| `POST` | `/api/build` | Agent Factory: build any artifact |
| `POST` | `/api/deploy` | Deploy a factory result |
| `POST` | `/api/orchestrate` | Multi-step complex task execution |
| `POST` | `/api/score` | Score code with fitness engine |
| `POST` | `/api/self-improve` | Self-improvement patching |
| `POST` | `/api/cowork` | Desktop co-work agent |
| `POST` | `/api/quick-chat` | Stateless single-shot chat |
| `POST` | `/api/analyze-file` | AI code review of local file |
| `POST` | `/api/export` | Export to IDE bridge (multi-target) |
| `POST` | `/api/native` | Native OS bridge (explorer/IDE/terminal) |
| `POST` | `/api/transcribe` | Local Whisper voice-to-text transcription |
| `POST` | `/api/hitl/resolve` | Approve or reject a pending Human-in-the-Loop request |
| `GET` | `/api/health` | System health + active vendors (public) |
| `GET` | `/api/auth-bootstrap` | Loopback-only API key bootstrap for local dashboard |
| `GET` | `/api/models` | Available models + pricing + vendor badges |
| `GET` | `/api/budget` | Cost & token report |
| `GET` | `/api/provenance` | Governance audit trail |
| `GET` | `/api/memory` | Memory system stats |
| `GET` | `/api/traces` | Execution traces with step durations |
| `GET` | `/api/hitl/pending` | Pending Human-in-the-Loop approval gates |
| `GET` | `/api/system` | Real-time CPU, RAM, and GPU telemetry |
| `GET` | `/api/artifact-types` | Supported Agent Factory artifact types & languages |
| `GET` | `/api/marketplace` | Published skills & artifacts in the marketplace |
| `GET` | `/api/ag-inbox` | Antigravity IDE inbox items |
| `GET` | `/api/vendor-health` | Vendor connection status |
| `GET` | `/api/compute` | Hardware detection (GPUs, CPU, RAM) |
| `GET` | `/api/ide-targets` | Configured IDE export targets |

### MCP Tools (`forge_mcp.py`: 13 Tools over JSON-RPC 2.0 `stdio`)

| Tool | Description |
|------|-------------|
| `vitalis_score` | 6-dimensional polyglot code fitness evaluation (`0-100` + grade `A+` to `F`) |
| `forge_compile` | Compile & execute `.sl` code through the 7-gate Vitalis pipeline |
| `forge_benchmark` | Benchmark `.sl` code across $N$ runs with Welford stats & 95% Student's $t$ CI |
| `forge_build` | Multi-LLM Agent Factory competition across 18 artifact types |
| `forge_orchestrate` | Architect + multi-model competitive challenge generation & evolution |
| `forge_research` | Multi-agent parallel research query |
| `forge_consensus` | Multi-agent query + authoritative synthesis |
| `forge_chat` | Cost-tracked chat with any configured cloud or local model |
| `forge_budget` | Live spend, token counters, per-provider breakdown, and optimization hints |
| `forge_market_search` | Search certified skills and artifacts in the Forge Marketplace |
| `forge_market_publish` | Publish a code artifact or skill with SHA-256 integrity hashing |
| `forge_provenance` | Inspect and verify the SHA-256 governance provenance chain |
| `forge_provider_status` | Inspect active LLM vendors and hardware compute capabilities |

---

## 🗺 Roadmap

- [x] Core engine (compiler, benchmark, evolution, arena)
- [x] CLI with demo mode
- [x] Vitalis JIT integration with native Rust hotpaths
- [x] Real LLM providers via OpenRouter (Claude, GPT, Gemini, DeepSeek)
- [x] **Multi-vendor smart routing** (direct Anthropic/OpenAI/Google/DeepSeek/xAI + OpenRouter fallback)
- [x] **Cross-platform compute detection** (NVIDIA, AMD ROCm, Apple Silicon, CPU-only)
- [x] **IDE-agnostic export bridge** (VS Code, Cursor, Windsurf, Antigravity, clipboard)
- [x] Budget & cost tracking with EMA spike detection
- [x] Enterprise governance (provenance chain, policy engine, circuit breaker)
- [x] Agent Factory (18 artifact types, 9 languages)
- [x] Auto-deployment wiring for all artifact types
- [x] Three-tier memory engine (working/episodic/semantic)
- [x] Self-improvement engine with fitness gating
- [x] Interactive dashboard with 10+ tabs
- [x] Native desktop bridge (File Explorer, VS Code, PowerShell)
- [x] Polyglot fitness engine (Python, Rust, Go, TypeScript, HCL, YAML, Dockerfile, Vitalis `.sl`)
- [x] Local model support via Ollama (GPU/CPU/split compute modes)
- [x] MCP server (13 tools, smart-routed, stdout-isolated JSON-RPC 2.0)
- [x] Deterministic tournament replay & A/B testing (`create_replay_config`, `run_replay`, `run_ab_test`)
- [x] **KLS Stochastic Localization Tilt Selection, Poincaré Spectral Diagnostics & Lean 4 Proof Factory (`v2.5.0`)**
- [x] **Dashboard DOM XSS Elimination, Security Gates, Subprocess `.sl` Isolation & Dec 2026 Models (`v2.6.1`)**
- [x] **AST Sandbox & PolicyEngine Deploy Enforcement, Cross-Platform FFI, HTTP/MCP Body Hardening & OSV Dependency Floor Remediation (`v2.6.2`)**
- [ ] SQLite evolution ledger
- [ ] Multi-user collaboration mode
- [ ] WebSocket real-time dashboard updates

---

## 🔒 Security

Please report suspected vulnerabilities privately via [GitHub Private Vulnerability Reporting](https://github.com/ModernOps888/the-forge/security/advisories/new) rather than public issues. Supported versions and sandbox/deployment boundaries are documented in [SECURITY.md](SECURITY.md).

## 📄 License

MIT License: see [LICENSE](LICENSE) for details.

## 🔧 Recent Changes (v2.6.2: AST Sandbox & PolicyEngine Hardening, HTTP/MCP Guards & Cross-Platform FFI)

- **`.sl` AST Sandbox & `PolicyEngine` Deploy Enforcement (`forge/compiler.py`, `forge/deployer.py`, `forge/governance.py`)**: Strengthened pure-Python `.sl` AST node allowlisting, dunder/reflection attribute blocking, and step-budget limits, and enforced `PolicyEngine` static gates directly inside `deployer.deploy()` before writing runnable artifacts.
- **HTTP POST Body, JSON-RPC 2.0 & Optional Dependency CVE Hardening (`forge_server.py`, `forge_mcp.py`, `pyproject.toml`, `requirements.txt`, `SECURITY.md`)**: Rejected negative or malformed `Content-Length` (`400`), oversized bodies (`413`), non-JSON `Content-Type` headers (`415`), and non-object JSON bodies (`400`); hardened `forge_mcp.py` JSON-RPC 2.0 notification/ping/object validation; raised optional dependency minimum versions to OSV-clean floors (`pillow>=13.0.0`, `pytest>=9.0.3`, `torch>=2.14.0`, `faster-whisper>=1.2.1`); enabled GitHub Private Vulnerability Reporting and added [SECURITY.md](SECURITY.md).
- **Cross-Platform Vitalis FFI Discovery, Fitness/Benchmark Rigor & Isolated Tests (`forge/vitalis_ffi.py`, `forge/fitness_engine.py`, `forge/arena.py`, `tests/`)**: Auto-detected `vitalis.dll`, `libvitalis.so`, and `libvitalis.dylib` across `VITALIS_ROOT` and sibling `./vitalis` or `../vitalis` directories, synced [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), and isolated `pytest` provenance/tools state into temporary directories (`15/15` suites passing).

<details>
<summary>Previous (v2.6.1: Security Hardening, Subprocess Isolation &amp; Dec 2026 Models)</summary>

- **Dashboard XSS Elimination (`dashboard/index.html`)**: Replaced all 30+ `innerHTML`/`outerHTML` sinks and inline `onclick` path interpolations with safe DOM node builders (`textContent`, `createElement`) and `data-*` delegated click handlers; updated `window.fetch` wrapper to preserve `Headers` instances.
- **HTTP Security Headers, CORS &amp; Auth-Bootstrap Hardening (`forge_server.py`)**: Emitted `Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer` on all HTML and API responses; locked `GET /api/auth-bootstrap` to `Sec-Fetch-Site: same-origin` / exact server origin; tightened CORS to exact server origin; fixed `log_request_custom` to log actual HTTP status codes; set `0o600` permissions on `.forge_key` on POSIX.
- **Opt-In Gates &amp; Path Containment**: Gated `POST /api/self-improve` behind `FORGE_ALLOW_SELF_IMPROVE=true` (default `false`) with `PolicyEngine.check_patch` validation; gated `_inject_url_context` behind `FORGE_ENABLE_URL_FETCH=true` with SSRF private/loopback/credential blocking and bounded reads; sanitized `payload_type`/`source_model`/`model` (`^[a-zA-Z0-9._-]+$`) and enforced resolved path containment in `_api_export` and `_api_cowork`.
- **PowerShell Policy Gate &amp; Subprocess `.sl` Sandbox (`forge/governance.py`, `forge/compiler.py`)**: Added dedicated PowerShell/shell denylist validation so commands in `_api_cowork` never fail-open on Python AST `SyntaxError`, and moved `.sl` fallback execution out of host-process `exec()` into an isolated bounded `python -I` subprocess with timeout.
- **December 2026 Frontier Models &amp; Cross-Platform Cleanup**: Updated `forge/providers.py`, `forge/budget.py`, `forge_mcp.py`, `dashboard/index.html`, and README to December 2026 active models (`gpt-6.3-astra`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`, `claude-fable-5-2`, `claude-mythos-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`, `gemini-3.8-flash`, `grok-4.7`, `deepseek-v4-pro`, `llama-4`), scrubbed legacy local path references, and guarded Windows-only OS calls cleanly.

</details>

<details>
<summary>Previous (v2.5.0: KLS Stochastic Localization, Multi-Trajectory Pruning & Lean 4 Proof Factory)</summary>

- **KLS Stochastic Localization Tilt Selection (`forge/evolution.py`)**: Added `StochasticLocalizationState` and `stochastic_localization_select()` implementing Eldan / Song-Zhang (2026, `arXiv:2610.01447`) continuous measure-tilting over isotropically preconditioned 64D code embeddings with quadratic confinement and standardized advantage weighting.
- **KLS Isoperimetric & Poincaré Spectral Diagnostics (`forge/benchmark.py`)**: Added `kls_spectral_diagnostics()` computing empirical fitness variance $\mathrm{Var}_\mu(f)$, discrete Dirichlet gradient energy $\mathbb{E}_\mu[\|\nabla_{\mathcal{G}} f\|^2]$, the Poincaré ratio $\hat{C}_{\text{Poincaré}}$ (`KLS500` bound verification $\le 500$), and Silverman KDE median hyperplane cut conductance $\hat{\psi}_{\text{KLS}}$.
- **Multi-Trajectory Dead-End Pruning & Human-Director Steering (`forge/arena.py`)**: Added `_prune_dead_end_trajectories()` and `director_hook` in `Arena` to prune stagnant lineages and focus population evaluations on high-gradient trajectories. Note: an author-run historical exploratory 10-seed A/B benchmark reported a +6.38 mean population fitness gain (`92.31` vs `85.93`, 59.5% variance reduction, Welch's $t = 4.59$, $p < 0.001$, Cohen's $d = 2.0527$); the standalone benchmark script is not bundled in this repository, and actual A/B deltas vary by challenge definition, provider seeds, and generation budget.
- **18th Artifact Type: Lean 4 Formal Proof Scaffold & Structural Scorer (`forge/factory.py`, `forge/deployer.py`, `forge/fitness_engine.py`)**: Added `lean4_proof` (`Proof.lean`, `lakefile.lean`, `lean-toolchain`) and a dedicated Lean 4 fitness scorer that penalizes `sorry`/`admit` placeholders (`SORRY_AXIOM_DETECTED`) and checks structural syntax (invoking local `lean` when installed, or heuristic scoring otherwise).
- **v2.4.0 Foundation**: Sandboxed pure-Python `.sl` lexer/parser/type-checker/interpreter fallback, AST alias-resolving `PolicyEngine`, SHA-256 parent-link tamper detection, and stdout-isolated JSON-RPC 2.0 MCP server.

</details>

---

<div align="center">

**Built with 🔥 by [ModernOps888](https://github.com/ModernOps888)**

*Where code is forged through competition, refined by evolution, and hardened by compilation.*

</div>

---

## Interactive Live Showcase & Infinity Tech Stack Ecosystem

- **The Forge Interactive Live Showcase & Evolution Arena Simulator:** [https://infinitytechstack.uk/the-forge](https://infinitytechstack.uk/the-forge)
- **Companion Evolution Judge (Vitalis v1333 JIT):** [https://infinitytechstack.uk/vitalis-v1333](https://infinitytechstack.uk/vitalis-v1333)
- **HARNESS Local 30B-32B Agent Engine:** [https://infinitytechstack.uk/harness](https://infinitytechstack.uk/harness)
- **Free Companion Courses:** [AI Agents Academy](https://infinitytechstack.uk/agents-academy) · [Rust Systems Academy](https://infinitytechstack.uk/rust-academy)
