# ChatGPT as primary orchestrator

1. Choose ChatGPT as the reasoning and synthesis host. Paste ORCHESTRATOR_POLICY.md into supported custom instructions or project instructions. Choose a project if you want the policy scoped to that work.
2. Add authorized MCP plugins: the Meek Labs Local AI Router for Bionic AI/LM Studio and, optionally, the reference Cloud Review Router or your own approved connector. Follow the provider's current setup manual. A remote ChatGPT instance cannot reach a local Python process via localhost alone.
3. For local stdio connections, use an eligible OpenAI Secure MCP Tunnel. Create your own tunnel and start the local client with the correct absolute Python/script path; use the official guide. For remote services use authenticated HTTPS and approved access controls. Do not put API keys into prompt text or upload secret files.
4. Set the primary model and available reasoning effort in the host UI. Fast/Instant for straightforward tasks; medium/standard for substantial multi-step work; high/extended for harder tasks when supported. The exact UI names and available levels vary; the instruction text cannot force a model picker or change reasoning settings.
5. Review discovered tools and authorize only what you intend to use. Enable one connector at a time for smoke testing. Keep paid calls disabled until you have reviewed provider prices, data handling and authorized an explicit model allowlist.
6. Test a simple question (should not delegate), a public synthetic comparison (may call one reviewer), and a multi-step security design (independent reviews only with allowed sanitized context). Ask the host to show actual tool results/model IDs, not a simulated answer.

## Add this host-specific instruction to the common policy

Use ChatGPT as the primary orchestrator, not the supplemental reviewer. Choose the fastest adequate available reasoning mode and ask for a supported higher-effort setting only when it is necessary. Do not claim you changed the model or effort without evidence. Consult enabled local/cloud MCP tools according to the common routing policy; a connector described in the prompt is not an installed connector. In direct-only mode do not invoke models. Preserve job IDs and finish requested reviews before synthesis. Never route private data to external inference. Cite authoritative sources retrieved independently and disclose only models and tools actually used.

Official setup:
- https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- https://developers.openai.com/api/docs/guides/secure-mcp-tunnels
