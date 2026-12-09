---
layout: default
title: "Copilot Coding (Cloud) Agent Governance"
nav_order: 6
permalink: /sections/cloud-agent/
last_reviewed: 2026-12-08
---

# Copilot Coding (Cloud) Agent Governance

Enable cloud-agent workflows with appropriate access, review, network, and cost controls. Choose settings based on your organization's needs and verify the coverage and limitations of each control.

### Network firewall
> **Official documentation**
> - [Customize the cloud agent firewall](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)

- Configured via the **"Internet access" tab** (org and repo level), with separate **"Copilot in the cloud"** and **"Copilot code review"** sections. Firewall rules are configured independently for each feature; check both rather than assuming one configuration covers both ([firewall guide](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)).
- Default: firewalled, with a recommended allowlist (OS package managers, container registries, language registries, CAs, Playwright download hosts) enabled.
- Blocked requests show up as a **warning in the PR body/comment** (address + command).
- **Limitations:** only covers processes launched via the agent's Bash tool, plus (in cloud sandboxes) the built-in Playwright MCP server and its browser processes. It **does not cover other MCP servers** (including repository-configured replacements for Playwright) **or setup-step processes**. It only operates inside the agent's environment (a GitHub Actions runner or a cloud sandbox) and is not a comprehensive security boundary, so don't treat it as a substitute for allowlisting MCP servers.
- Org owners can set **Enable firewall** and **Recommended allowlist** to Enabled, Disabled, or *Let repositories decide* (default), and can disable **Allow repository custom rules**. Org custom allowlist entries can't be deleted at repo level and are combined with repo rules. Entries can be a domain (includes subdomains) or a URL (limited to that scheme, host, and path prefix). Repo settings locked by an org-level Enabled/Disabled value can't be changed per repository.

### Workflow & merge safety
> **Official documentation**
> - [Configuring cloud agent settings](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/configuring-agent-settings)
> - [Changelog: New tools, triggers, and cost controls for Copilot Automations](https://github.blog/changelog/2026-10-28-new-tools-triggers-and-cost-controls-for-copilot-automations)
>
> **Related sections:** [Network-Level Controls]({{ '/sections/network-controls/' | relative_url }})

- GitHub Actions workflows **do not auto-run** on agent-authored pushes by default — a human must click "Approve and run workflows," especially important if the diff touches `.github/workflows/`.
- Repo admins can toggle built-in validation tools (security scanning, code-review "second opinion") for the cloud agent.
- Agent changes always land as a PR; human review/merge is the default, but an automation with merge permission can merge it without a human.

### MCP + cloud agent
Choose controls for the **execution environment**, not the client that starts the session ([managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings)):

| Managed control | Cloud sandbox | Cloud GitHub Actions |
|---|---|---|
| `allowedMcpServers`, `deniedMcpServers` | Supported | Not supported |
| Bypass-mode disable, granular `deny`/`ask`/`allow`, assisted-permissions disable | Supported | Not supported |
| `enabledPlugins`, `extraKnownMarketplaces`, `strictKnownMarketplaces` | Not supported | Supported |
| `sandbox`, `telemetry`, `remoteControl` | Not supported | Not supported |

Cloud sandboxes are the default where users can select an environment; assigning issues and pull-request `@Copilot` mentions still use GitHub Actions. Neither environment supports [MCP private-registry enforcement](https://docs.github.com/en/copilot/reference/supported-surfaces-for-policies). Do not rely on MCP allow/deny lists for Actions-based work. See the [complete support matrix]({{ '/sections/managed-settings/#supported-keys' | relative_url }}).

### Copilot Automations: triggers, tools, and cost controls
> **Official documentation**
> - [Changelog: New tools, triggers, and cost controls for Copilot Automations](https://github.blog/changelog/2026-10-28-new-tools-triggers-and-cost-controls-for-copilot-automations)
> - [Create automations (cloud agent)](https://docs.github.com/copilot/how-tos/use-copilot-agents/cloud-agent/create-automations#setting-ai-credits-limits)

- Automations combine prompts, **triggers** (when to run), and **tools** (what the automation may do); each automation uses only the tools you select.
- New triggers: the REST API (external systems), 24 more GitHub events, and chaining via "Automation run succeeded/failed" triggers. A trigger's **"Can be triggered by"** setting defaults to `Only users`; `Users and Copilot` lets Copilot-authored events (such as a PR opened by Copilot) fire it.
- New tools include merging pull requests and retrying workflow runs, plus tools from custom MCP servers — review these when approving automations.
- **Cost controls:** optional AI-credit limits per run, day, week, or month. Automations without limits run as before.

### Custom instructions honored by cloud agent
> **Official documentation**
> - [Best practices for using Copilot to work on tasks: adding custom instructions](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results#adding-custom-instructions-to-your-repository)

Cloud agent reads, in addition to org-wide custom instructions: `.github/copilot-instructions.md` (repo-wide), `.github/instructions/**/*.instructions.md` (path-specific), `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` — all discovered automatically, no managed-settings toggle required.
