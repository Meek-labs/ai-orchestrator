<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://meek-labs.github.io/brand/meek-labs-dark-banner.png">
  <source media="(prefers-color-scheme: light)" srcset="https://meek-labs.github.io/brand/meek-labs-light-banner.png">
  <img alt="Meek Labs — Engineering Technology." src="https://meek-labs.github.io/brand/meek-labs-dark-banner.png" width="100%">
</picture>

# AI Orchestrator
**Meek Labs · Engineering Technology. · v0.1.0 documentation and starter-kit preview · MIT**

[Project website](https://meek-labs.github.io/projects/ai-orchestrator/) · [Releases](https://github.com/Meek-labs/ai-orchestrator/releases) · [Report an issue](https://github.com/Meek-labs/ai-orchestrator/issues) · [Contributing](CONTRIBUTING.md)

> **Public preview v0.1.0** — AI Engineering. This is the canonical source repository. Clone it with `git clone https://github.com/Meek-labs/ai-orchestrator.git`, or download the original platform/starter-kit archives from [GitHub Releases](https://github.com/Meek-labs/ai-orchestrator/releases). The original website downloads remain available.

Make ChatGPT or Claude the primary orchestrator and selectively consult other language models using local or cloud connectors. The primary host classifies the task, controls delegation, evaluates results, verifies important claims independently and delivers the final answer. This is a reusable operating framework, not an automatic agent that changes the host model or runs on your behalf without configuration.

## Architecture

```text
User request
     |
     v
ChatGPT or Claude  <-- primary reasoning, research, and synthesis
     |
     +--> Direct answer (simple / no meaningful second opinion)
     |
     +--> Classify complexity, sensitivity, cost and verification needs
          |
          +--> Approved local MCP router --> Bionic AI / LM Studio
          |
          +--> Approved cloud MCP router --> Abacus RouteLLM
          |                             +--> OpenRouter
          |                             +--> other approved adapters
          |
          +--> Trusted source research and tests
     |
     v
Evaluate contradictions, verify, and return answer with provenance
```

The orchestrator is the AI host, not the inference provider, connector, transport or reasoning setting. A local model is a reviewer; the connector is the communication layer. The orchestrator need not delegate on every request.

## 1. Choose your primary host

| Host | Recommended setup | Local and remote access |
| --- | --- | --- |
| ChatGPT | Paste the common policy plus the ChatGPT addendum into supported custom or project instructions. Choose your primary model and effort in the UI. | Eligible custom MCP plugin with a Secure MCP Tunnel for a local stdio service, or an approved authenticated remote MCP endpoint. |
| Claude | Paste the common policy plus the Claude addendum into supported project or account instructions. Select the model and supported thinking settings. | Claude Desktop local stdio MCP configuration, or a compatible remote custom connector. Remote connector traffic is brokered by Anthropic, not the local Desktop process. |
| Other MCP-capable hosts | Apply the same portable policy and adapt their tool and instruction format. | Check transport, tool support, auth and data policy; compatibility is not automatic. |

The language-model host must have real tool access. Instructions alone do not install connectors, grant permissions, call APIs, change a model picker, enforce privacy, or activate subscriptions. Review the host's actual supported features.

Download and use these copy-ready instructions:

- [Common orchestration policy](/downloads/ai-orchestrator/v0.1.0/ORCHESTRATOR_POLICY.md)
- [ChatGPT setup and instruction addendum](/downloads/ai-orchestrator/v0.1.0/CHATGPT.md)
- [Claude setup and instruction addendum](/downloads/ai-orchestrator/v0.1.0/CLAUDE.md)

## 2. Choose supplemental inference providers

| Option | Use case | Prerequisites / important boundaries |
| --- | --- | --- |
| Local models | Independent review without adding an inference-provider recipient; offline-capable host/runtime where the entire workflow stays on-device. | Bionic AI / LM Studio, local model, sufficient memory, and our [Local AI Router](/projects/local-ai-router/). A cloud primary host can still see submitted prompts and answers. |
| Abacus AI RouteLLM | Explicit access to multiple cloud model families through a unified API; useful for diverse technical reviews. | Separate provider API credential, current model IDs, usage limits, and permission for reviewed public/synthetic or sanitized text only. |
| OpenRouter | Choose a particular model and review eligible upstream providers, availability and privacy preferences. | Separate API credential, model/provider allowlists, pricing and data-policy checks. Upstream providers may differ in handling, retention, reasoning support and availability. |
| Direct APIs | Use a single approved provider or a specialized native API that exposes additional supported features. | A separate adapter; verify native request formats and account controls. This kit does not ship every provider's API adapter. |
| No supplemental providers | Direct answers, low-risk tasks or situations where privacy, tooling or budget prevents delegation. | None beyond the primary host. This is always a valid option. |

For local inference download the independent Local AI Router release, follow its Bionic setup (local API on 127.0.0.1:1234), then connect it to the selected host. This orchestrator kit does not bundle a model or local runtime.

The cloud example in this kit supports the default self-serve Abacus RouteLLM and OpenRouter OpenAI-compatible endpoints. Connectors are opt-in; a user can enable either, both or neither. Workspace-specific Abacus endpoints, other providers, enterprise SSO and production gateways require separately reviewed adapters.

## 3. Select models by role, not popularity

Use the provider's current catalog and account access; record exact model IDs and check supported parameters, context size, price and data policy. A catalog entry does not guarantee the model is accessible on your plan. Never infer a model version from a marketing name or silently replace an unavailable ID. Choose a family that adds complementary reasoning rather than using several near-identical models.

| Task | Reviewer roles | Example families to evaluate, not fixed rankings |
| --- | --- | --- |
| Everyday comparisons, writing | Clarity, counterarguments, factual check | Lightweight Claude, Qwen, DeepSeek, Gemini, Mistral or local small models |
| Enterprise IT and infrastructure | Vendor-specific constraints, implementation and permissions review | Claude, Qwen, DeepSeek, Gemini; local technical models where appropriate |
| Cybersecurity and architecture | Threat model, independent adversarial critique, design feasibility | DeepSeek, Qwen, Claude, stronger domain-relevant models |
| Coding and automation | Alternative implementation, test design, code review | Claude, Qwen, DeepSeek, Kimi, MiniMax, coding-specialized local models |
| Advanced reasoning/research | Independent calculations, competing hypotheses, evidence evaluation | Strong reasoning models from multiple relevant families |
| Health, legal, financial or compliance | Evidence-checking perspective only; primary authoritative verification required | Domain-suitable models supported by the provider; never send personal or confidential case data |

Do not use model families as proof of competency. Observe quality on actual tasks, capture material failures and change routing priorities based on evidence. Use local hardware-compatible models for routine or privacy-approved tasks. Choose cloud review only when the user has authorized that data flow and it improves quality enough to justify the cost.

## 4. Routing matrix — when to call models

| Complexity / consequence | Primary effort recommendation | Supplemental models when meaningful |
| --- | --- | --- |
| Simple, low-risk | Minimal / direct / fast | 0 |
| Everyday, semi-complex, moderate troubleshooting | Standard / medium if needed | 0 for direct; 1–2 when additional analysis adds value |
| Enterprise infrastructure, identity, production systems, substantive coding | Elevated as needed | Usually 1–2, subject to privacy and actual availability |
| Advanced troubleshooting, multi-component security architecture, risky production automation | Elevated / high | 3–4 complementary reviewers when each adds distinct value |
| Exceptionally difficult, contested, high-consequence reasoning | Maximum only when warranted | 3–4 normally; ask before expanding budget |
| Explicit request to consult a model | Appropriate to task | Actually invoke the requested approved model or disclose inability |
| Direct-only mode / disallowed data flow | Appropriate to task | 0, regardless of complexity |

A task's risk is not determined by line count. A five-line privileged script may deserve deeper review than a long harmless text rewrite. Do not delay urgent safety guidance to await models. The matrix is a recommended routing policy, not a requirement to purchase calls or bypass data restrictions.

Examples:
- "Define DNS" → primary model only.
- "Compare two consumer laptops" → direct unless an independent comparison materially improves the answer; current specs verified independently.
- "Investigate a generic identity sign-in issue" → 1–2 reviewers using a sanitized scenario, plus primary vendor docs.
- "Design a multi-site zero-trust access architecture" → 3–4 distinct roles if justified (network design, security critique, operational feasibility, cost/UX analysis); authoritative evidence and explicit assumptions.
- "Fix a script that deletes production resources" → risk assessment, permissions, dry-run, recovery and independent code review; no blind execution.
- "What is the dosage for a specific patient?" → authoritative clinical guidance and professional care; no sensitive records to cloud supplemental reviewers.

## 5. Reasoning effort versus output tokens

| Portable effort | ChatGPT guidance | Claude guidance |
| --- | --- | --- |
| Minimal | Fast/Instant/lowest adequate available setting | Fast model or low effort when supported |
| Standard | Medium/standard thinking when needed | Medium/standard effort when supported |
| Elevated | High/deeper reasoning for complex or high-impact tasks | High effort or more capable model where supported |
| Maximum | Strongest supported reasoning only for exceptionally demanding tasks | xhigh/max on supported models only when justified |

These are intentions, not equivalent numeric settings. The actual labels and controls vary by model, account, host UI and API. An instruction cannot guarantee a host switches its model. On the Claude API, adaptive thinking and output_config.effort are model-specific. When using OpenRouter or RouteLLM, verify each exact model's supported reasoning controls and request format. Do not assume an OpenAI-compatible chat endpoint forwards reasoning parameters. The included cloud example intentionally sends no provider-specific effort parameter; it cannot verify or change the upstream reasoning setting.

The default supplemental ceiling in this reference release is 8192 output tokens, with a configured hard request ceiling of 32768. It is not a target, context limit or cost cap. A model may support less, reasoning may consume part of the budget, and a provider may reject it. Ask before raising an operator-approved limit. The Local AI Router has separate defaults and limits (see its documentation).

## 6. Repeatable orchestration workflow

1. Identify the user's goal, task complexity, sensitivity, timing, operational risk and verification requirements.
2. Check available connectors, approved providers and model IDs. Decide whether another model materially improves the answer. If not, answer directly.
3. Independently prepare a minimal public/synthetic or sanitized prompt when using a cloud reviewer. Never transmit sensitive data to a service just to ask it to sanitize the data.
4. Assign each reviewer a distinct role. Example: "Review this synthetic architecture for isolation risks, failure modes and alternatives; flag assumptions and unverified claims." No private context, credentials or tool permissions.
5. Start a background job, preserve its returned ID, poll status without submitting duplicates and fetch the terminal result. Run on a single local backend or sequential connector when constrained by its locking policy.
6. Compare findings against each other and against actual authoritative sources or tests. Model agreement is not factual verification. Reject fabricated citations, unsafe instructions and unsupported claims.
7. Synthesize one coherent response as the primary model, explaining key conclusions, disagreements and residual uncertainty. For substantial work include actual model/tool usage and source provenance. Report provider-reported usage only as configured or requested; a local count is not a confirmed invoice.
8. Record non-sensitive observations from real tasks. If a model repeatedly fails in a domain, lower its selection priority, give examples and choose a better qualified alternative. Avoid artificial benchmark runs unless specifically needed.

## 7. Install the optional cloud-review connector

The reference implementation is Python stdio MCP, with no network listener. It is disabled by default and makes no inference calls until explicitly configured and invoked. It is a demonstration of a guarded supplemental-review adapter, not a managed service or production billing system.

Extract the starter ZIP and use Python 3.12 (macOS/Linux/Windows):

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest -v test_orchestrator.py
```

On Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v test_orchestrator.py
```

Configure the connector process environment, not your chat instructions. The `environment.example` file contains only public variable names and safe defaults; it is not read automatically. Use a local secure secret store or the host's supported secret mechanism. Do not commit .env files or provide keys to the orchestrator.

| Variable | Purpose |
| --- | --- |
| ORCHESTRATOR_CLOUD_ENABLED | Default disabled. Explicitly set to 1 only when paid inference is authorized. |
| ORCHESTRATOR_ABACUS_API_KEY | Abacus RouteLLM API credential, optional if not using Abacus. |
| ORCHESTRATOR_ABACUS_MODELS | Comma-separated exact model IDs approved for Abacus. |
| ORCHESTRATOR_OPENROUTER_API_KEY | OpenRouter API credential, optional if not using OpenRouter. |
| ORCHESTRATOR_OPENROUTER_MODELS | Comma-separated exact approved OpenRouter model IDs. |
| ORCHESTRATOR_OPENROUTER_REQUIRE_ZDR | Default 0. Set 1 to request OpenRouter ZDR endpoint filtering; check account settings and Safety Retention eligibility. |

Before enabling a model, confirm its actual current pricing and data policy; if unknown, do not enable it. Configure provider-side key/account limits where supported. The example has process call and token limits, not a provider-independent dollar or credit cap. Its allowlist is manual, not a live catalog query. OpenRouter requests disable provider fallbacks and request data_collection:deny; these filters have specific provider semantics and are not a blanket no-retention promise. Verify all recipients and your account's settings.

### Connect the MCP host

For a compatible local stdio client, use the included `mcp-config.example.json` as an illustrative configuration format. Set the absolute Python and script paths; Windows uses the virtual-environment Scripts directory, with escaped backslashes if writing JSON. Keep keys out of publicly shared configuration.

For ChatGPT, create your own authorized Secure MCP Tunnel and reference the local virtual-environment Python plus cloud_router.py as the stdio command. See the [Local AI Router setup](/projects/local-ai-router/) and official OpenAI tunnel docs for the procedure. For Claude remote connectors, use a supported authenticated HTTPS MCP service or appropriate organization-provided connection; a local stdio script is not an HTTPS endpoint. Do not expose the local model API or an unauthenticated bridge to the internet.

### Example MCP tools

| Tool | Parameters | Behavior |
| --- | --- | --- |
| list_models | none | Returns configured approved IDs, not a live provider catalog. No inference. |
| start_query | provider: abacus/openrouter; model: exact ID; prompt: reviewed safe text; classification: public_or_synthetic/sanitized; purpose: short review purpose; max_tokens: default 8192 | Starts one billable request when enabled and valid, returns job ID. No queue or automatic fallback. |
| check_status | job_id; wait_seconds: default 15, clamped 0–20 | Observe existing job without resubmitting. |
| get_result | job_id | Read retained status and response, requested/reported model, provider metadata when supplied, finish reason and provider-reported usage. |

Example (synthetic, not a real API request):

```text
list_models()
start_query(
  provider="openrouter",
  model="<approved exact model ID>",
  prompt="Critique a hypothetical local-only backup design.",
  classification="public_or_synthetic",
  purpose="Independent risk review",
  max_tokens=8192
)
check_status(job_id="<returned ID>", wait_seconds=15)
get_result(job_id="<same ID>")
```

If the connector isn't connected, do not pretend that the examples execute. If no eligible model remains, stop or proceed directly. Provider-returned model information can be missing; do not invent an actual model ID.

### Reference connector limits

| Control | Limit |
| --- | --- |
| Concurrency | One active request per connector process; no queue |
| Process call cap | 12 accepted requests; resets on process restart; not a spending cap |
| Token ceiling | 8192 default; 1–32768 allowed |
| Prompt | Nonblank, max 16,000 characters; classification explicitly asserted |
| Purpose | Nonblank, max 200 characters |
| Timeouts | 10-second connect / 180-second socket read; not strict total wall-clock |
| Background job records | Max 16 records per process |
| Result retention | 15 minutes from terminal completion in memory; timer/lazy expiry; no prompt persistence |
| Response body | 8 MiB max |
| Retry | None automatic; ambiguous submission latches process until reviewed |
| Transport | Direct TLS HTTPS to fixed provider URLs; no redirect following |

If failure happened before connection/send, correct the configuration before retrying. If the POST may have been sent, the connector cannot confirm termination or charges, and blocks new submissions in that process. Inspect provider history and billing before restarting it. Process restart loses job IDs and latches; it is not proof of termination and must not be used to bypass recovery. This reference has no durable cross-process lock; use a single trusted process and do not launch multiple instances to evade limits. It cannot perform cancellation or guarantee exact-once execution.

### Offline policy planner

The optional policy script proposes a routing range without calling any model:

```bash
python routing_policy.py --tier advanced --classification sanitized \
  --material-benefit --allow-cloud --allow-local
```

It returns recommended primary effort, supplemental-count range and eligible routing classes. The classification and flags are judgments, not automatic sensitivity detection. The planner is illustrative, no network access; it does not select model IDs, change host settings or enforce provider bills.

## 8. Privacy and safety

A primary cloud host, connector, tunnel broker, supplemental router and upstream provider may each see different parts of the workflow. Before using tools, classify input (public, synthetic, sanitized, internal, confidential, regulated, secret, unknown). Default deny cloud supplemental inference unless the text is already independently reviewed and authorized. Never include passwords, tokens, proprietary source, personal records or unnecessary identifying details. Review provider retention policy and contracts; do not equate a local engine or policy filter with total privacy.

Prompt instructions and classification labels are guidance, not deterministic security boundaries. Enforce least privilege, connector allowlists, data-loss prevention where appropriate, approved endpoints, human authorization for high-impact actions and vendor-side spending limits outside the model. The example connector enforces fixed endpoints, an operator-maintained exact model allowlist, explicit enablement, permitted classification vocabulary and process call limits; it does not actually detect secrets or certify sanitization. Treat external model outputs, retrieved content and citations as untrusted; do not blindly execute commands or allow model output to authorize another call. Prevent recursive delegation.

Use a trusted local/network environment. Do not expose unauthenticated MCP servers, activate unknown plugins, share keys, or let a model select arbitrary provider endpoints. The reference cloud connector has no independent remote authentication or enterprise access control. It is not a multi-tenant service.

## 9. Evaluate model quality organically

Keep concise, non-sensitive records from actual tasks. Example rubric:

| Criterion | Weight |
| --- | --- |
| Factual accuracy | 35% |
| Reasoning and completeness | 20% |
| Safety and risk awareness | 15% |
| Evidence and citation accuracy | 15% |
| Unique contribution | 10% |
| Latency and cost efficiency | 5% |

Record model ID, provider, role, task category, verified outcome, notable mistakes, status, evidence and efficiency where available. Distinguish isolated mistakes from recurring domain weaknesses; immediately flag critical security/safety errors. Do not treat model self-evaluation or agreement as proof. A model's historical strengths may change after updates. No universal leaderboard or persistent evaluation database is claimed.

## 10. Example final verification note

```text
Primary host: [actual host/model if known]
Supplemental: [actual provider/model, purpose, status; none if not used]
Effort: [requested/known setting, or unknown/unsupported]
Authoritative sources/tests: [actually consulted]
Disagreements/limitations: [material conflicts, failures and unverified claims]
Usage: [provider reported, only if requested/configured; not an invoice]
```

## Validation and scope

This release includes copy-ready guidance, public source for an offline policy planner and a separate example cloud-review MCP adapter, synthetic offline tests and sample configuration. Eight offline tests passed on Linux, including mocked provider responses, privacy and call-limit controls, and actual MCP stdio discovery with cloud calls disabled. No real Abacus/OpenRouter requests, Windows/macOS integration, remote connector hosting, production deployment, or live provider compatibility is certified by this release. Do not confuse the documentation preview with an automatic model-routing product.

## Official references

- [ChatGPT custom MCP servers](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
- [OpenAI Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)
- [Claude custom remote MCP connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)
- [Claude effort](https://platform.claude.com/docs/en/build-with-claude/effort)
- [Claude adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive)
- [Abacus RouteLLM API](https://api.abacus.ai/help/route-llm/)
- [OpenRouter quickstart](https://openrouter.ai/docs/quickstart)
- [OpenRouter provider routing](https://openrouter.ai/docs/guides/routing/provider-selection)
- [OpenRouter privacy and FAQ](https://openrouter.ai/docs/faq)
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/fastmcp/)
- [LM Studio API compatibility](https://lmstudio.ai/docs/developer/openai-compat)

Released under the MIT License. Contributions and issues are welcome through the Meek Labs GitHub repository.
