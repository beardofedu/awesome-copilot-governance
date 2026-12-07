---
layout: default
title: "MCP Server Governance (Deep Dive)"
nav_order: 4
permalink: /sections/mcp-governance/
last_reviewed: 2026-12-07
---

# MCP Server Governance (Deep Dive)

> **Official documentation**
> - [MCP server usage in your company](https://docs.github.com/en/copilot/concepts/enterprise/mcp-management)
>
> **Related sections:** [Enterprise & Org Policies]({{ '/sections/enterprise-org-policies/' | relative_url }}) · [Managed Settings]({{ '/sections/managed-settings/' | relative_url }})

### Master switch
"MCP servers in Copilot" policy must be **Enabled everywhere** (enterprise or org) or no MCP servers run at all — under AI controls → **MCP**.

### Allowlist/denylist via managed-settings (recommended)
> **Official documentation**
> - [Configuring an MCP server allowlist for your enterprise](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)
>
> **Related section:** [Managed Settings: supported keys]({{ '/sections/managed-settings/#supported-keys' | relative_url }})

```json
{
  "allowedMcpServers": [
    { "serverUrl": "https://api.githubcopilot.com/*" },
    { "serverCommand": ["npx", "@playwright/mcp@latest"] }
  ],
  "deniedMcpServers": [
    { "serverCommand": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "/"] }
  ]
}
```

**Evaluation order:**
1. Always allow built-in default servers (e.g. built-in GitHub MCP server).
2. Block anything matching `deniedMcpServers`.
3. If `allowedMcpServers` exists, block anything not matched.
4. Block if URL/command has an unresolved variable (`${VAR}`) — can't be verified.

If multiple `managed-settings.json` sources apply, all settings apply cumulatively (deny from anywhere blocks; allow must match at every layer that defines one).

**Scope and conflicts** ([allowlist guide](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)):
- **Cloud environment matters:** both allowlists and denylists apply in cloud sandboxes, **not** cloud GitHub Actions environments. The initiating client's local support does not determine cloud enforcement ([managed settings support table](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings)).
- `allowedMcpServers` and `deniedMcpServers` cover MCP servers in user and repository settings, but **not** servers defined in repository custom agent profiles. To prevent those from starting, make sure the domains they need aren't allowed by the organization or repository custom firewall.
- If you're moving from a custom registry, set **Restrict MCP access to registry servers** to *Allow all* (and optionally clear the registry URL) to avoid conflicts with the allowlist.
- Malformed JSON is treated as an empty allowlist. If a client can't retrieve or discover a policy layer, it keeps the previously enforced policy, so the effective policy can get stricter but not looser.

Matching details from the [managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#allowedmcpservers):

- Each entry must contain exactly one matcher: `serverName` (exact, case-sensitive, no wildcards; users choose these labels, so use it only where identity doesn't matter), `serverUrl` (remote HTTP/SSE servers only; `*` wildcards for subdomains or path prefixes), or `serverCommand` (local stdio servers only; exact command and arguments, no wildcards).
- Omitting `allowedMcpServers` allows all servers (subject to `deniedMcpServers`); an empty array blocks everything except built-in default servers.
- Before matching, `serverUrl` values are normalized: lowercase scheme and host, Punycode host names, default ports removed, percent-encoded host octets decoded, fragments and trailing DNS dots removed. Wildcards in the host can't match across `/` into the path.
- First-party servers such as the built-in GitHub MCP server are exempt from `deniedMcpServers`. In Copilot CLI, the account's MCP policy still applies to them: if it disables MCP, the built-in GitHub server doesn't start.
- In Copilot CLI, setting `allowManagedMcpServersOnly` to `true` in **MDM** managed settings limits eligible servers to the managed allowlist, servers from managed or force-enabled plugins, and any fixed managed-MCP deployment. Lower-precedence user or workspace allowlist entries can't broaden it, and `deniedMcpServers` still applies.

### MCP Registry (public preview — NOT the recommended method)
> **Official documentation**
> - [MCP private registry enforcement](https://docs.github.com/en/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement)

- Host your own v0.1-spec MCP registry, or use **Azure API Center** as backing store.
- Enterprise/org config: AI controls → MCP → set **MCP Registry URL**, then **Restrict MCP access to registry servers**: *Allow all* vs *Registry only*.
- GitHub's MCP management overview lists this method as "public preview, not prioritized for development".
- **Limitation:** enforcement matches by server name/ID only — bypassable by editing local config. **Not supported for cloud agent at all.** Prefer the [managed-settings allowlist]({{ '/sections/mcp-governance/#allowlistdenylist-via-managed-settings-recommended' | relative_url }}) for anything that must be airtight.
- `Registry only` applies to remote and local servers; local server IDs must exactly match their registry IDs.

| Client | Registry display | Registry-only enforcement |
|---|---|---|
| Copilot CLI | ✅ | ✅ v1.0.11+ |
| Copilot cloud agent | ❌ | ❌ |
| Eclipse | ✅ | ✅ v4.38+ |
| JetBrains | ✅ | ✅ v1.5.64+ |
| Visual Studio | ✅ | ✅ v18.4.0+ |
| VS Code | ✅ | ✅ v1.109.3+ |
| Xcode | ✅ | ✅ v0.47.0+ |

Eclipse, JetBrains, and Xcode require pre-release versions for MCP management features.

For users with multiple Copilot seats, private-registry policy resolves in this order: parent-enterprise scope over organization scope, then stricter *Registry only* over *Allow all*, then the most recently uploaded registry when scope and strictness tie.

### Distributing MCP servers through a plugin marketplace
> **Official documentation**
> - [MCP server usage in your company](https://docs.github.com/en/copilot/concepts/enterprise/mcp-management#distribute-mcp-servers-through-a-plugin-marketplace)

If your enterprise already uses a plugin marketplace, approved MCP server configurations can ship alongside skills in the same plugins, so you maintain one catalog instead of a separate registry. On supported clients, combine `strictKnownMarketplaces` (restricts marketplace sources) with `strictPluginOnlyCustomization` including `mcp` (blocks standalone user and project MCP configurations while allowing eligible plugin and managed sources). These source restrictions don't replace allowlists and denylists; keep those rules if you also need to restrict server URLs or commands. Before retiring a registry policy, verify the replacement controls cover every affected client and session type. See [Plugin Marketplaces]({{ '/sections/plugin-marketplaces/' | relative_url }}).

### Comparison

| | `managed-settings.json` allowlist | Custom registry |
|---|---|---|
| Status | GA | Public preview |
| Matching | URL / stdio command / name — secure | Name/ID only — bypassable |
| Cloud agent support | Cloud sandbox only; not GitHub Actions | No |

### GitHub-verified connectors (public preview)

GitHub-verified MCP servers ("connectors") are rolling out in public preview: 26 services at launch (including Slack, Figma, Notion, Sentry, Linear, Atlassian Rovo, Cloudflare, Vercel, Work IQ), connected once with sign-in and usable across the Copilot app, Copilot CLI, VS Code, Copilot in the cloud, and GitHub Mobile. For Business and Enterprise users, the **Editor preview features** policy must be enabled. If an enterprise MCP allowlist is configured, an administrator must add the GitHub-verified servers to it ([changelog](https://github.blog/changelog/2026-10-28-connect-your-tools-to-copilot-without-all-the-setup)). On Nov 18, 2026, eight more connectors joined the preview (Box, Buildkite, Calendly, ClickUp, Mixpanel, Supabase, Webflow, Wix). If your enterprise MCP allowlist lists connectors individually rather than with a wildcard, an administrator must [add the new connectors](https://docs.github.com/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist#allowing-copilot-connectors); some services (for example Box MCP access) must also be enabled by an admin on the service side ([changelog](https://github.blog/changelog/2026-11-18-connect-supabase-box-calendly-and-more-to-copilot)). On Dec 3, 2026, 17 more connectors joined the public preview (Algolia, Attio, Azure DevOps, BrowserStack, ClickHouse, Cypress, Evernote, Fathom, Fireflies, Granola, Klaviyo, Plaid, PlanetScale, Sanity, Semgrep, Todoist, Trello). The same prerequisites apply: Business and Enterprise need the **Editor preview features** policy, and an allowlist that lists connectors individually needs the new connectors added. Some services have their own requirements; for example, Azure DevOps needs a Microsoft Entra ID account, and a Cypress Cloud admin must turn on the Cloud MCP integration ([changelog](https://github.blog/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/)). The original announcement does not describe how registry policies or other MCP policy interactions affect connectors; see [Known Gaps]({{ '/sections/known-gaps/' | relative_url }}).

Connectors are remote MCP servers, matched with `serverUrl`. With no `allowedMcpServers`, they're allowed unless a `deniedMcpServers` entry matches. Once an allowlist exists, add `{ "serverUrl": "https://api.github.com/copilot-connectors/api/v1/connectors/*/mcp" }` to allow all current and future connectors, or add each connector's URL from the [connector URL table](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist#connector-urls). Deny rules win, so the wildcard allow entry plus specific deny entries allows all but the blocked connectors; denying the wildcard URL blocks them all.
