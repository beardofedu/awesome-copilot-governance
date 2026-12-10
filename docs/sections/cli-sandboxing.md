---
layout: default
title: "Copilot CLI & App Sandboxing"
nav_order: 7
permalink: /sections/cli-sandboxing/
last_reviewed: 2026-12-10
---

# Copilot CLI & App Sandboxing

> **Official documentation**
> - [Administering Copilot CLI for your enterprise](https://docs.github.com/en/copilot/how-tos/copilot-cli/administer-copilot-cli-for-your-enterprise)
> - [About local sandboxing](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)
> - [Enterprise managed settings reference: `sandbox`](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#sandbox)
> - [Configuring local sandbox settings: masking environment variables](https://docs.github.com/en/copilot/how-tos/cloud-and-local-sandboxes/configuring-local-sandbox-settings#masking-environment-variables)
> - [Using local sandboxing](https://docs.github.com/en/copilot/how-tos/cloud-and-local-sandboxes/using-local-sandboxing)
>
> **Related sections:** [Managed Settings]({{ '/sections/managed-settings/' | relative_url }}) · [Cloud Agent Governance]({{ '/sections/cloud-agent/' | relative_url }})

- Enterprise AI controls → **Copilot Clients → Copilot CLI** dropdown enables/disables CLI independently of the Copilot app.
- `permissions.disableBypassPermissionsMode`: disables "YOLO"/bypass-all mode.
- **Corrected:** [local sandboxing is generally available](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available/) in Copilot CLI, the GitHub Copilot app, and VS Code Agent Host sessions. The [`sandbox` managed-settings key]({{ '/sections/managed-settings/#sandbox-sub-properties' | relative_url }}) enforces on the app as well as Copilot CLI — minimum restrictions on command execution, filesystem/network access, credentials, local MCP/LSP servers — cumulative-restrictive across MDM/server/file/user layers (see the [precedence exception]({{ '/sections/managed-settings/#precedence' | relative_url }})).
- **Isolation boundary:** local sandboxing provides lightweight OS-level process, filesystem, and network containment, **not a separate virtual machine or container**. Copilot CLI's built-in file tools run in the unsandboxed CLI process: the OS sandbox cannot constrain their file operations. Those tools check the configured sandbox policy themselves on a **best-effort** basis; do not assume every tool has OS-enforced isolation ([sandbox overview](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)).
- **Linux local-network limitation (CLI and app):** bubblewrap cannot control local-network access independently for spawned processes, including shell commands and local MCP/LSP servers. The local-network setting still applies to **in-process operations**, such as web requests and remote MCP connections; do not treat it as an independent local-network boundary for spawned commands ([sandbox overview](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)).
- **Corrected:** `sandbox` also enforces for Agent Host sessions in VS Code 1.138.0+, and the CLI's `/sandbox disable` is a session-only opt-out that only `allowBypass: false` blocks.
- **VS Code sandbox prompts (November 2026 releases, VS Code 1.145–1.148):** when a command is blocked by file or folder restrictions, Copilot can retry it inside the sandbox with updated permissions. With sandbox bypass enabled, the approval dropdown can grant access for the session, the workspace, or the user without letting the command run outside the sandbox. Interactive prompts from `sudo -A`, `ssh`, and `git` (password, passphrase, or confirmation) appear in chat. The response goes only to the requesting program, not to the model, when the connection can carry it privately; in some relayed sessions, users can only cancel the prompt ([changelog](https://github.blog/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/)).
- In app sessions, the embedded runtime enforces the *complete* effective managed `sandbox` object, including properties not shown in the app's own project settings UI — the app only displays the user's project settings, not per-setting managed locks.
- **Masked environment variables (local sandbox):** users can mask extra env vars via the `/sandbox` **Credentials** tab or `sandbox.credentials.envVars` (each with non-empty `injectHosts`); sandboxed processes get placeholders and a local proxy injects real values only into HTTPS request headers to those hosts. Git/`gh` auth use this automatically when their authentication settings are enabled. Adding an inject host does not grant network access, and an approved sandbox bypass runs the command with real secrets and no masking.
- Model selection in CLI is capped to whatever models are enterprise-enabled; custom model API keys can be supplied by admins.
