# The Forge: Enterprise Architecture Document

**Version:** 2.6.1  
**Date:** 2026-12-20  
**Classification:** Architecture Reference  
**Author:** Principal AI Systems Architect  

---

## 1. Executive Summary

The Forge is a **zero-mandatory-dependency Python 3.12+ multi-LLM orchestration, Agent Factory, and evolutionary `.sl` code tournament platform**. Solutions are compiled through the Vitalis 7-gate pipeline (native Rust FFI, Cargo CLI, or AST-sandboxed pure-Python `.sl` worker fallback), benchmarked with real multi-run statistics, and evolved through **KLS Stochastic Localization** and biologically-inspired operators.

**Key Differentiator:** Deterministic compilation, AST/policy governance, and multi-run statistical evaluation act as an impartial arbiter across competing LLMs without requiring third-party Python runtime dependencies.

**Core Implemented Capabilities (v2.6.1):**
- **Compiler pipeline (3-tier):** Native Vitalis FFI (`vitalis.dll` on Windows, `libvitalis.so` on Linux, `libvitalis.dylib` on macOS; auto-detected from `VITALIS_ROOT`, `VITALIS_LIB_PATH`, `./vitalis`, or `../vitalis`), Vitalis Cargo CLI (`~400ms`), and built-in AST-sandboxed `python -I` worker fallback (`<2ms`, zero external dependencies).
- **Statistical benchmark:** Welford online stats with Student's $t$ 95% CI, Welch's $t$-test, MAD outlier detection, real multi-run `benchmark_execution()` sampling for Arena champions, and KLS / Poincare spectral diagnostics (`kls_spectral_diagnostics`).
- **Selection & evolution:** KLS Stochastic Localization Tilt Selection (`stochastic_localization_select`), Boltzmann, Bayesian UCB1, quantum annealing, Multi-Trajectory Dead-End Pruning, all-time best `Tournament.champion` tracking, and 8 operators (3 crossover + 5 mutation with Levy flight magnitudes).
- **Agent Factory & Deployer:** 18 artifact types across 9 languages (`python`, `rust`, `go`, `typescript`, `hcl`, `yaml`, `dockerfile`, `vitalis`, `lean4`), polyglot 6-dimension `fitness_engine` (invoking local `lean` when installed or structural syntax heuristic scoring for `lean4`), and `PolicyEngine`-enforced deployment (`deployer.py` blocks writes on blocking policy violations unless `allow_unsafe=True`).
- **Governance & web hardening:** SHA-256 hash-chained `.forge_provenance.json`, 10-policy AST-aware + PowerShell-hardened `PolicyEngine`, thread-safe `CircuitBreaker`, loopback-default HTTP binding (`127.0.0.1`), `X-Forge-Key` auth, `Sec-Fetch-Site: same-origin` `/api/auth-bootstrap`, exact-origin CORS, CSP/security headers, DNS-resolved SSRF guard, and zero `innerHTML`/`outerHTML` DOM XSS sinks in `dashboard/index.html`.

---

## 2. System Context

```mermaid
graph TB
    subgraph External["External LLM Providers & Clients"]
        Claude["Anthropic Claude API"]
        GPT["OpenAI GPT API"]
        Gemini["Google Gemini API"]
        OtherLLM["DeepSeek / xAI / OpenRouter / Ollama"]
        MCPClients["MCP Clients (stdio JSON-RPC 2.0)"]
        Browser["Web Browser / Desktop Tray"]
    end

    subgraph TheForge["The Forge (Python 3.12+ Stdlib Core)"]
        Server["HTTP Server (forge_server.py)<br/>31 REST Endpoints + Dashboard"]
        MCP["MCP Server (forge_mcp.py)<br/>13 JSON-RPC 2.0 Tools"]
        CLI["CLI (forge_cli.py)<br/>12 Commands"]
        Arena["Arena Orchestrator &<br/>Evolution Engine"]
        Factory["Agent Factory &<br/>Policy-Gated Deployer"]
        Compiler["Vitalis Compiler Bridge<br/>(Native FFI / CLI / Python Fallback)"]
        Benchmark["Statistical Benchmark &<br/>Polyglot Fitness Engine"]
        Telemetry["ExecutionTracer &<br/>SHA-256 Provenance Chain"]
        Storage["JSON & Filesystem Storage<br/>(tools/, memory/, marketplace/, .forge_provenance.json)"]
    end

    Browser --> Server
    MCPClients --> MCP
    Server --> Arena
    Server --> Factory
    MCP --> Arena
    MCP --> Factory
    CLI --> Arena
    Arena --> Claude
    Arena --> GPT
    Arena --> Gemini
    Arena --> OtherLLM
    Factory --> Claude
    Factory --> GPT
    Factory --> Gemini
    Factory --> OtherLLM
    Arena --> Compiler
    Compiler --> Benchmark
    Benchmark --> Arena
    Arena --> Telemetry
    Factory --> Telemetry
    Telemetry --> Storage
    Arena --> Storage
    Factory --> Storage
```

> Note: `the-forge` is self-contained and exposes its own built-in `forge_mcp.py` JSON-RPC 2.0 MCP server and `forge/tracer.py` `ExecutionTracer`. External services such as `MCPlex Gateway` or `AgentLens Observability` are **not** embedded in or required by this repository.

---

## 3. Seven-Layer Architecture

### Layer 1: Data Layer: Persistence & Provenance

#### Implemented Persistence (JSON & Filesystem)

| Component | Implemented Storage | Purpose |
|-----------|---------------------|---------|
| **Champion & Tournament Output** | Filesystem `.sl` + JSON (`tools/champion_<slug>.sl`, `tools/tournament_<slug>.json`; override via `FORGE_TOOLS_DIR`) | Saves evolved champion source code and tournament summaries from `forge_cli.py` |
| **Provenance Ledger** | Atomic JSON file (`.forge_provenance.json`; override via `FORGE_PROVENANCE_PATH`) | SHA-256 hash-chained tamper-evident audit trail (`forge/governance.py`) |
| **Three-Tier Memory Store** | In-RAM working memory + JSON files (`memory/episodic.json`, `memory/skills.json`, `memory/instructions.json`) | Session context, EMA-decayed episodic memories, and prompt-injected skills (`forge/memory.py`) |
| **Marketplace Catalog** | Filesystem JSON index + artifact files (`marketplace/`) | Certified `SkillDNA` and generated artifacts with SHA-256 integrity hashing (`forge/marketplace.py`) |
| **Fingerprint Index & Genealogy** | In-memory SHA-256 dedup set + `Submission` parent IDs | Prevents re-evaluating duplicate submissions and records parent-child lineage inside `Tournament` |
| **Execution Traces** | In-memory `ExecutionTracer` ring (`forge/tracer.py`) | Per-step latency and workflow diagnostics exposed via `GET /api/traces` |

#### Planned Roadmap (Not Yet Implemented)

| Roadmap Item | Current Status | Notes |
|--------------|----------------|-------|
| **SQLite Evolution Ledger** | Unimplemented (see `README.md` Roadmap) | Zero SQLite code exists in v2.6.1; all current persistence uses atomic JSON and filesystem artifacts |
| **Multi-User Collaboration Mode** | Unimplemented (see `README.md` Roadmap) | Current server targets single-operator loopback usage (`127.0.0.1`) |
| **WebSocket Real-Time Dashboard Updates** | Unimplemented (see `README.md` Roadmap) | Dashboard currently uses standard HTTP polling / fetch against `forge_server.py` |

**Data Flow:** Every `.sl` submission is fingerprinted (SHA-256 of normalized source) in memory before compilation. Duplicates are tracked for novelty scoring, and tournament events are recorded to the atomic SHA-256 hash-chained JSON provenance ledger. Deterministic replay configurations can be exported and re-run via `forge/replay.py`.

### Layer 2: Orchestration Layer: Multi-LLM Dispatch

```
┌─────────────────────────────────────────────────────────┐
│                   ARENA ORCHESTRATOR                    │
│                                                         │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌──────────┐  │
│  │ Claude   │  │  GPT    │  │ Gemini  │  │ DeepSeek │  │
│  │ Direct   │  │ Direct  │  │ Direct  │  │ / Ollama │  │
│  └────┬────┘  └────┬────┘  └────┬────┘  └────┬─────┘  │
│       │             │            │             │        │
│       └─────────────┴────────────┴─────────────┘        │
│                         │                               │
│              Smart Direct-First Routing                 │
│              OpenRouter Fallback Relay                  │
│              Budget & EMA Cost Spike Tracking           │
│              Gen-0 Reflection + Evolutionary Loop       │
└─────────────────────────────────────────────────────────┘
```

**Provider Contract (`ProviderFn`):**
```python
def provider(description: str, function_signature: str) -> str:
    """
    Input:  Natural language description + .sl function signature
    Output: Complete .sl source code implementing the function
    """
```

Providers are pluggable. `forge/providers.py` implements direct `urllib.request` clients for Anthropic (`anthropic-version: 2026-10-21`), OpenAI, Google Gemini, DeepSeek, xAI, OpenRouter fallback, and local Ollama. `Arena` accepts any callable matching `ProviderFn`, including `mock_provider()` for offline testing.

### Layer 3: Compiler Layer: The Impartial Judge

**Component:** 3-tier Vitalis `.sl` compilation pipeline (`forge/compiler.py` + `forge/vitalis_ffi.py`):

1. **Tier 1: Native Vitalis FFI (`ctypes.CDLL`, `<5ms`)**:
   - Auto-detects platform shared library filename: `vitalis.dll` (Windows), `libvitalis.so` (Linux), `libvitalis.dylib` (macOS).
   - Search order: `VITALIS_LIB_PATH` / `SLANG_LIB_PATH` -> `VITALIS_ROOT/target/{release,debug}` -> auto-detected `./vitalis` and `../vitalis` sibling directories -> local fallback paths.
   - Executes scalar `fn main() -> i64` programs directly via `slang_compile_and_run` and exposes native Rust `hotpath_*` statistical ops.
2. **Tier 2: Vitalis Cargo CLI (`~400ms`)**:
   - Runs `cargo run --manifest-path <VITALIS_ROOT>/Cargo.toml` when `VITALIS_ROOT` has `Cargo.toml` without a compiled shared library (or when `VITALIS_ISOLATED=1`).
3. **Tier 3: Built-in Pure-Python `.sl` Sandbox Fallback (`<2ms`, default when standalone)**:
   - Used automatically when no Vitalis checkout is present, and for library-only snippets (no `fn main()`) or non-scalar array challenges (`-> [i64]`, `insertion_sort`, `merge_sorted`, `array_concat`) that exceed the scalar `i64` FFI return ABI.
   - Enforces AST safety validation before execution (blocking all `_`-prefixed dunder/private attribute accesses, `import`/`from`, `lambda`, non-whitelisted method calls outside `_SlList.{len,get,set,push,slice}`, and computed call targets) and executes inside a persistent `python -I -u` worker subprocess with per-run timeout.

**Seven Compilation Gates:**

```
┌──────┐    ┌───────┐    ┌────────────┐    ┌──────┐    ┌────────────┐    ┌─────────┐    ┌─────────┐
│ LEX  │ -> │ PARSE │ -> │ TYPE CHECK │ -> │ LINT │ -> │ CAPABILITY │ -> │ COMPILE │ -> │ EXECUTE │
└──┬───┘    └───┬───┘    └─────┬──────┘    └──┬───┘    └─────┬──────┘    └────┬────┘    └────┬────┘
   │            │              │              │              │               │              │
   v            v              v              v              v               v              v
 Reject      Reject        Reject          Score         Reject          Reject          Score
 (syntax)    (grammar)     (types)        (quality)     (unsafe ops)    (codegen)       (output)
```

**FFI Integration Architecture:**

```python
# Primary path: cross-platform ctypes shared library -> <5ms
# vitalis.dll (Win) / libvitalis.so (Linux) / libvitalis.dylib (macOS)
libvitalis <-- ctypes.CDLL <-- forge/vitalis_ffi.py <-- forge/compiler.py

# Key FFI functions used:
slang_compile_and_run(source)  ->  i64 result (scalar main() -> i64)
slang_check(source)            ->  JSON error list
slang_lex(source)              ->  JSON token list
slang_parse_ast(source)        ->  AST debug string
slang_dump_ir(source)          ->  SSA IR dump

# Safety pre-flight:
1. validate_safety()      : capability + Python dunder introspection gate
2. slang_check() / AST    : safe type-check & AST sandbox validation
3. slang_compile_and_run() / _py_run() : execution only after pre-flight passes
```

### Layer 4: Benchmark Layer: Statistical Scoring

**Native Rust hotpaths with exact pure-Python fallbacks (`forge/compiler.py` + `forge/benchmark.py`):**

| Operation | Vitalis Hotpath (when FFI active) | Standalone Fallback |
|-----------|-----------------------------------|---------------------|
| Mean | `hotpath_mean` | Pure Python Welford / mean |
| Standard deviation | `hotpath_stddev` | Pure Python sample stddev |
| Percentiles (p50/p95/p99) | `hotpath_p95`, `hotpath_percentile` | Pure Python linear interpolation |
| Median & MAD outliers | `hotpath_median` | Pure Python median + MAD |
| Welch's t-test | Uses hotpath stddev | Pure Python Welch's $t$ + normal/Student CI |
| Pareto front | `hotpath_pareto_front` | Pure Python dominance filter |
| Shannon diversity | `hotpath_shannon_diversity` | Pure Python normalized entropy |
| Code quality | `hotpath_code_quality_score` | Pure Python complexity heuristic |
| Weighted composite | `hotpath_weighted_score` | Pure Python clamped weighted sum |
| Adaptive fitness | `hotpath_adaptive_fitness` | Pure Python generation-adaptive blend |
| KLS / Poincare diagnostics | Pure Python (`kls_spectral_diagnostics`) | Empirical Dirichlet energy, Poincare ratio, KDE cut |

**The Six Fitness Dimensions:**

| Dimension | Weight | Measurement | Module |
|-----------|--------|-------------|--------|
| Correctness | 30% | Test case pass rate / syntax & type checks (`lean` CLI when installed for Lean 4) | `forge/arena.py`, `forge/fitness_engine.py` |
| Performance | 25% | Relative execution speed + multi-run `benchmark_execution()` timing | `forge/benchmark.py` |
| Code Quality | 15% | Cyclomatic/cognitive complexity & structure | `forge/fitness_engine.py` |
| Robustness | 15% | Error handling, boundary guards, adaptive score | `forge/fitness_engine.py` |
| Efficiency | 10% | Compile/runtime latency proxy & algorithmic patterns | `forge/benchmark.py` |
| Novelty | 5% | Cosine distance from population n-gram embeddings | `forge/evolution.py` |

**Adaptive Weight Shifting:** Early generations prioritize correctness; later generations emphasize performance and code quality via `adaptive_fitness_score`.

### Layer 5: Evolution Layer: The Genetic Engine

**Selection Operators (Native Rust Hotpaths + Pure-Python Fallbacks):**

| Operator | Implementation | Strategy |
|----------|----------------|----------|
| KLS Stochastic Localization | `stochastic_localization_select` | Continuous measure-tilting over 64D code embeddings with quadratic confinement (Eldan / Song-Zhang, `arXiv:2610.01447`) |
| Boltzmann selection | `hotpath_boltzmann_select` | Temperature-controlled softmax (T->0 greedy, T->inf uniform) |
| Bayesian UCB | `hotpath_bayesian_ucb` | Balance exploitation (high fitness) with exploration |
| Quantum annealing | `hotpath_quantum_anneal_accept` | Probabilistic acceptance to escape local optima |
| Elite passthrough | Python sort + `Tournament.champion` | Top N elites carry forward; `Tournament.champion` returns the all-time highest-fitness submission across all generations |

**Crossover Operators (3, Header/Body/Footer Isolated):**

| Operator | Description |
|----------|-------------|
| Uniform | Each inner body line randomly chosen from parent A or B (`_split_function` preserves signature & closing brace) |
| Single-point | Swap inner body tails at a random body line |
| AST-Aware | Swap brace-balanced logical blocks between parents |

**Mutation Operators (5):**

| Operator | Description | Magnitude |
|----------|-------------|-----------|
| Swap lines | Swap two adjacent body lines | Fixed |
| Insert guard | Add early-return guard clause | Fixed |
| Change constant | Alter numeric literal | Levy flight magnitude (`hotpath_levy_step`) |
| Add comment | Inject descriptive comment | Fixed |
| Rename variable | Rename `let` binding | Fixed |

**Temperature Scheduling:** Annealing temperature decays exponentially per generation: `T(g) = T_0 * decay^g`. Generations `1..N` apply heuristic crossover and mutation to refine Gen-0 LLM seeds without extra LLM API calls.

### Layer 6: Observability Layer: Built-In ExecutionTracer & Provenance Telemetry

Observability is implemented directly inside `the-forge` with zero external collector dependencies:
- **`forge/tracer.py` (`ExecutionTracer`)**: Records timestamped multi-step execution traces (`thought`, `action`, `observation`, `result`, per-step `duration_ms`), exposed via `GET /api/traces`.
- **`forge/governance.py` (`ProvenanceChain`)**: Appends SHA-256 hash-chained records for compilations, tournaments, builds, exports, and native bridge calls to `.forge_provenance.json`, exposed via `GET /api/provenance` and MCP `forge_provenance`.
- **`forge/budget.py` (`BudgetTracker`)**: Tracks per-provider tokens, USD spend, and EMA cost spike alerts, exposed via `GET /api/budget` and MCP `forge_budget`.

**Example Provenance & Trace Structure per Submission:**
```
submission_id: abc12345
├── origin
│   ├── provider: claude
│   ├── generation: 4
│   ├── parent_a: xyz789
│   ├── parent_b: def456
│   └── mutations: [crossover_uniform, const_7->12]
├── compilation
│   ├── gate_reached: execute
│   ├── compile_time_ms: 1.8
│   └── warnings: []
├── fitness
│   ├── correctness: 1.00
│   ├── performance: 0.92
│   ├── code_quality: 0.87
│   ├── novelty: 0.73
│   └── total: 91.7
└── provenance_hash: sha256(payload | parent_hash)
```

### Layer 7: Governance Layer: Safety & Control

| Control | Actual Implementation (v2.6.1) |
|---------|--------------------------------|
| Capability & AST sandbox | `validate_safety()` + `_transpile_sl_to_python()` AST walk reject file/network/process/dlopen ops, `_`-prefixed dunder attributes, imports, lambdas, and non-whitelisted method calls |
| Type safety | `type_check()` pre-flight before JIT/execution and inside `_vitalis_correctness()` |
| Execution timeout | Configurable per-submission timeout in isolated `python -I` worker subprocess or CLI |
| Policy-enforced deployment | `PolicyEngine` blocks unsafe artifacts in `deployer.deploy()` (returning `blocked=True`, writing zero files) unless `allow_unsafe=True` is explicitly set |
| Opt-in host gates | `FORGE_ALLOW_SHELL_EXEC`, `FORGE_ALLOW_SELF_IMPROVE`, and `FORGE_ENABLE_URL_FETCH` all default to `false` |
| Champion monotonicity | `Tournament.champion` selects the all-time highest-fitness submission across all generations; `welch_t_test()` provides statistical A/B comparison |
| Convergence detection | Shannon diversity + EMA stale counter + dead-end trajectory pruning |
| Kill switch & circuit breaker | `tournament.status = "halted"` freezes evolution; thread-safe `CircuitBreaker` guards failing providers with single-probe half-open recovery |
| Audit trail | SHA-256 parent-linked provenance ledger with tamper detection (`verify_integrity()`) |

---

## 4. Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        DEPLOYMENT                           │
│                                                             │
│  ┌──────────────────┐   ┌────────────────────────────────┐  │
│  │ Python 3.12+     │   │ Optional Native Vitalis Engine │  │
│  │ Stdlib Core      │   │ vitalis.dll / libvitalis.so /  │  │
│  │ (forge package)  │   │ libvitalis.dylib (auto-detect) │  │
│  └────────┬─────────┘   └───────────────┬────────────────┘  │
│           │                             │                   │
│           └──────────────┬──────────────┘                   │
│                          │                                  │
│               ┌──────────┴──────────┐                       │
│               │   FORGE CORE SDK    │                       │
│               └──────────┬──────────┘                       │
│                          │                                  │
│        ┌─────────────────┼─────────────────┐                │
│        v                 v                 v                │
│  ┌───────────┐    ┌─────────────┐   ┌───────────────┐       │
│  │    CLI    │    │ HTTP Server │   │  MCP Server   │       │
│  │forge_cli  │    │forge_server │   │  forge_mcp    │       │
│  │  (12 cmd) │    │127.0.0.1 UI │   │(stdio, 13 fn) │       │
│  └───────────┘    └─────────────┘   └───────────────┘       │
└─────────────────────────────────────────────────────────────┘
```

**Prerequisites:**
- **Required:** Python 3.12+ (standard library only; zero mandatory pip packages; optional `pip install -e ".[dev]"` installs `pytest`).
- **Optional:** Compiled `ModernOps888/vitalis` checkout (`VITALIS_ROOT`, `VITALIS_LIB_PATH`, or `./vitalis` / `../vitalis` sibling directory) for native FFI acceleration; local `lean` CLI for kernel-checked Lean 4 proof scoring.

---

## 5. Data Flow: Complete Tournament Lifecycle

```mermaid
sequenceDiagram
    participant U as User / CLI / MCP
    participant A as Arena
    participant P as LLM Providers
    participant C as Vitalis Compiler
    participant B as Benchmark
    participant E as Evolution
    participant S as JSON / Filesystem

    U->>A: forge challenge sort.json
    A->>P: Generate Gen-0 solutions (with reflection retries)
    P-->>A: .sl source code (xN providers)

    loop Each Submission
        A->>C: validate_safety(source)
        C-->>A: safe / violations
        A->>C: compile_and_run(source)
        C-->>A: output or gate error
    end

    A->>B: benchmark_execution(champion, runs)
    B-->>A: BenchmarkResult (p50/p95/CI)
    A->>B: compute_fitness(6 dimensions)
    B-->>A: FitnessScore (composite)
    A->>B: compute_pareto_front(objectives)
    B-->>A: non-dominated set

    loop Generations 1..N
        A->>E: evolve_generation(parents)
        Note over E: KLS Stochastic Localization<br/>Boltzmann / Bayesian UCB<br/>Crossover (3 ops)<br/>Levy mutation (5 ops)
        E-->>A: offspring population
        A->>C: compile + score all
        A->>B: KLS spectral diagnostics + pruning
        A->>A: convergence check (Shannon entropy)
    end

    A->>S: record provenance & save tools/champion_<slug>.sl
    A-->>U: Tournament result (all-time best champion)
```

---

## 6. Vitalis FFI Surface: Functions Used

### Compiler Pipeline
| Function | Signature | Purpose |
|----------|-----------|---------|
| `slang_compile_and_run` | `(char*) -> i64` | Full JIT compile + execute (scalar `i64`) |
| `slang_check` | `(char*) -> char*` | Type-check only (safe pre-flight) |
| `slang_lex` | `(char*) -> char*` | Tokenize to JSON |
| `slang_parse_ast` | `(char*) -> char*` | Parse to AST debug string |
| `slang_dump_ir` | `(char*) -> char*` | Lower to SSA IR dump |
| `slang_version` | `() -> char*` | Compiler version string |

### Native Evolution Engine
| Function | Signature | Purpose |
|----------|-----------|---------|
| `slang_evo_register` | `(char*, char*) -> void` | Register evolvable function |
| `slang_evo_evolve` | `(char*, char*) -> i64` | Submit new variant |
| `slang_evo_set_fitness` | `(char*, f64) -> void` | Feed fitness score |
| `slang_evo_get_generation` | `(char*) -> u64` | Current generation |
| `slang_evo_rollback` | `(char*, u64) -> i64` | Rollback to generation |
| `slang_evo_get_source` | `(char*) -> char*` | Get current source |

### Statistical Hotpaths (20+, with Pure-Python Fallbacks)
| Function | Purpose |
|----------|---------|
| `hotpath_mean` | Numerically stable mean |
| `hotpath_stddev` | Sample standard deviation |
| `hotpath_median` | Median value |
| `hotpath_p95` | 95th percentile |
| `hotpath_percentile` | Arbitrary percentile |
| `hotpath_weighted_score` | Weighted composite, clamped [0,1] |
| `hotpath_code_quality_score` | Multi-factor quality score |
| `hotpath_adaptive_fitness` | Generation-adaptive multi-objective |
| `hotpath_boltzmann_select` | Softmax selection probabilities |
| `hotpath_quantum_anneal_accept` | Metropolis + tunneling acceptance |
| `hotpath_bayesian_ucb` | UCB1 acquisition score |
| `hotpath_levy_step` | Heavy-tailed step magnitude |
| `hotpath_shannon_diversity` | Normalized entropy |
| `hotpath_pareto_front` | Non-dominated solution indices |
| `hotpath_pareto_dominates` | Pairwise dominance check |
| `hotpath_cosine_similarity` | Vector similarity |
| `hotpath_cma_es_mean_update` | CMA-ES weighted mean |
| `hotpath_ema_update` | Exponential moving average |
| `hotpath_softmax` | Numerically stable softmax |
| `hotpath_entropy` | Shannon entropy (bits) |

---

## 7. Security Model

```
THREAT MODEL (v2.6.1)
═══════════════════════════════════════════════════════════

Threat: LLM generates malicious .sl code (including Python sandbox escapes)
  Mitigation 1: Capability gate rejects file/network/process/dlopen and
    Python dunder introspection (__class__, __base__, __subclasses__,
    __globals__, __builtins__, BuiltinImporter, load_module)
  Mitigation 2: AST sandbox in _transpile_sl_to_python() blocks all
    _-prefixed attribute accesses, imports, lambdas, computed calls,
    and method calls outside _SlList.{len,get,set,push,slice}
  Mitigation 3: Isolated `python -I` worker subprocess with hard timeout
  Boundary Note: `python -I` is not an OS container/VM; run untrusted
    multi-tenant workloads inside a container or VM.

Threat: Agent Factory outputs unsafe Python/shell code
  Mitigation 1: PolicyEngine blocks unsafe deploys in deployer.deploy()
    unless allow_unsafe=True is explicitly requested
  Mitigation 2: PowerShell normalization strips backtick escapes and
    blocks obfuscated invocations and secondary interpreters
  Mitigation 3: Host shell execution (FORGE_ALLOW_SHELL_EXEC) and
    self-improvement (FORGE_ALLOW_SELF_IMPROVE) are disabled by default

Threat: Web Dashboard XSS, CSRF, or SSRF
  Mitigation 1: Zero innerHTML/outerHTML/eval sinks in dashboard/index.html
  Mitigation 2: Loopback-only default bind (127.0.0.1), X-Forge-Key auth,
    Sec-Fetch-Site: same-origin on /api/auth-bootstrap, exact-origin CORS,
    and strict CSP/X-Frame-Options/nosniff/no-referrer headers
  Mitigation 3: URL fetching (FORGE_ENABLE_URL_FETCH=false by default)
    validates DNS-resolved IPs against private/loopback/link-local ranges
```

---

## 8. Performance Characteristics

| Operation | Native FFI Mode | Python Fallback | Cargo CLI Mode |
|-----------|-----------------|-----------------|----------------|
| Compile + run (simple fn) | **3-5ms** | **1-3ms** | 400-500ms |
| Type-check only | **1-2ms** | **<1ms** | 300-400ms |
| Lex only | **<1ms** | **<1ms** | 250-350ms |
| Hotpath stat function | **<1us** | **<20us** | N/A |
| 5-run champion benchmark | **~20ms** | **~10ms** | ~2,000ms |

Native FFI mode provides an **80-100x speedup** over Cargo CLI mode while the built-in Python fallback ensures zero-dependency execution on Windows, Linux, and macOS.

---

*Document updated for The Forge v2.6.1 (ModernOps888/the-forge).*
