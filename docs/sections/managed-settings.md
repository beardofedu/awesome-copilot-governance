---
layout: default
title: "`managed-settings.json` — Enterprise Governance Settings"
nav_order: 3
permalink: /sections/managed-settings/
last_reviewed: 2026-12-10
---

# `managed-settings.json` — Enterprise Governance Settings

Use managed settings to establish consistent agent behavior, enable approved integrations, and apply safeguards where they are needed.

**Build your policy:** use the [managed settings generator]({{ '/sections/managed-settings-generator/' | relative_url }}) for guided controls, advanced settings, and copy-ready JSON with deployment instructions.

> **Official documentation**
> - [Enterprise managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings)
> - [Configuring enterprise-managed settings](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/configure-enterprise-managed-settings)

### Precedence
1. MDM-managed settings
2. Server-managed settings
3. File-based settings
4. User-level settings

Exception: in Copilot CLI, VS Code Agent Host sessions, and the Copilot app, the `sandbox` key doesn't follow precedence — MDM, server, file, and user sandbox restrictions **combine in the most-restrictive direction** (only ever tightens).

For `permissions.disableBypassPermissionsMode`, `"disable"` also wins across all layers: a lower-precedence value or team override cannot relax it ([reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#disablebypasspermissionsmode)).

### Supported keys

Support below follows the [managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings). Client columns describe **local sessions**; cloud-session support depends on the cloud environment, not the initiating client. Cloud sandboxes are the default where selectable, but assigning issues and `@Copilot` mentions in pull requests still use GitHub Actions. Cloud `model` defaults apply only to sessions started from the website, CLI, or VS Code.

| Key | Purpose | CLI | VS Code | Copilot app | Cloud sandbox | Cloud GitHub Actions | JetBrains |
|---|---|---|---|---|---|---|---|
| `strictKnownMarketplaces` | Permit plugin installs only from explicitly listed marketplaces (empty array = no marketplace installs) | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ |
| `extraKnownMarketplaces` | Add enterprise-approved marketplaces | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ |
| `enabledPlugins` | Enable/disable specific plugins by `PLUGIN@MARKETPLACE` | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ |
| `allowedMcpServers` | Allowlist MCP servers (URL/command match); unmatched = blocked | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| `deniedMcpServers` | Hard-block matching MCP servers, always wins over allow | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| `permissions.disableBypassPermissionsMode` | Disable "YOLO"/bypass-all-approvals mode | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| `permissions.deny` | Block specific operations | ✅ | ✅ (Agent Host) | ✅ | ✅ | ❌ | ❌ |
| `permissions.ask` | Require fresh approval for specific operations | ✅ | ✅ (Agent Host) | ✅ | ✅ | ❌ | ❌ |
| `permissions.allow` | Permit specific operations without a prompt | ✅ | ✅ (Agent Host) | ✅ | ✅ | ❌ | ❌ |
| `permissions.disableAssistedPermissionsMode` | Set `true` to stop users enabling [assisted permissions](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#disableassistedpermissionsmode) (LLM-evaluated auto-approval of clearly safe requests); does not disable bypass mode | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| `permissions.defaultMode` | Default permission mode for new sessions: `manual`, `assisted`, or `allow-all`; a default, not a lock ([details](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#defaultmode)) | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| `features.computerUse` | Set `false` to prevent users enabling [computer use](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#featurescomputeruse) (local settings can't override); `true` or omitted leaves it to users | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ |
| `features.browserUse` | Set `false` to prevent users enabling browser use (public preview; needs the GitHub Copilot Chrome extension); `true` or omitted leaves it to users ([announcement](https://github.blog/changelog/2026-11-17-let-github-copilot-interact-with-your-browser/), [reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings)) | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ |
| `model` | Set the default model for new conversations; cloud launch scope above applies | ✅ | ✅ | ✅ | ✅ | ✅ | Unclear (see below) |
| `autoTier` | Default Auto routing tier when `model` is `"auto"`: `efficiency`, `balance`, `intelligence`, `unmanaged` (most→least restrictive); needs CLI 1.0.87-0+ / VS Code 1.140.0+ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| `fusionTier` | Default effort level when `model` is `fusion`: `standard`, `high`, `max`, `unmanaged` (most→least restrictive); plain string locks, `{ "overridable": ... }` provides a default; needs CLI 1.0.104-3+ / VS Code 1.144.0+ / Copilot app 1.1.33-4+ / JetBrains plugin 1.21.0+ ([details](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#fusiontier)) | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ |
| `strictPluginOnlyCustomization` | Require selected categories (`skills`, `agents`, `hooks`, `mcp`, `extensions`) to come from eligible plugins or managed settings. Accepts `true`, `false`, or a category array, optionally wrapped in `{ "overridable": VALUE }` ([details](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#strictpluginonlycustomization)) | Unspecified | ✅ (Agent Host) | Unspecified | Unspecified | Unspecified | Unspecified |
| `communication.support.url` | Informational HTTP(S) organization help URL; Copilot CLI can link to it when directing users to an administrator ([reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#communicationsupporturl)) | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| `sandbox` | Minimum sandbox: command exec, filesystem/network access, credentials, local MCP/LSP servers (cumulative-restrictive); including this key enforces a minimum client version ([source](https://github.blog/changelog/2026-10-13-enterprise-managed-settings-enforcement-updates/)) | ✅ | ✅ (Agent Host, VS Code 1.138.0+) | ✅ | ❌ | ❌ | ❌ |
| `telemetry` | Route usage data to your own OpenTelemetry collector; fine-grained `capture` classes for identity and content ([details](#telemetry-capture-controls)) | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ |
| `forceRemoteSettingsRefresh` | Require a fresh server-managed settings fetch at startup; server delivery starts enforcing after first receipt, MDM/file can enforce from first startup ([details](https://github.blog/changelog/2026-10-13-enterprise-managed-settings-enforcement-updates/)) | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| `remoteControl` | Restrict remote control of sessions hosted on this device by SSO org authorization | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |

`permissions.model` is a legacy fallback only; use the top-level `model` key in new configurations.

The reference explicitly confirms `strictPluginOnlyCustomization` for **VS Code Agent Host**, although its support table omits the key. `true` restricts all five categories, `false`/omitted adds no restriction, and an array restricts only those categories. `extensions` means executable Copilot extensions and canvas providers, **not VS Code Marketplace extensions**. Eligible plugins need not be force-enabled; other permissions, MCP, and sandbox policies still apply. The [generator]({{ '/sections/managed-settings-generator/' | relative_url }}) includes this control; other clients remain unspecified ([reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#strictpluginonlycustomization)).

For JetBrains `model` support, the [October 10 announcement](https://github.blog/changelog/2026-10-10-new-controls-and-chat-improvements-in-copilot-for-jetbrains/) says it is supported, while the current reference marks it unsupported. Treat this as an unresolved [known gap]({{ '/sections/known-gaps/' | relative_url }}), not a confirmed enforcement guarantee.

### Permission modes: assisted permissions

[Assisted permissions are generally available](https://github.blog/changelog/2026-10-26-github-copilot-assisted-permissions-generally-available) in Copilot CLI, the Copilot app, and VS Code: a language model evaluates each command, file-path, or URL request; clearly safe requests proceed and the rest need approval. Admin levers ([reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#permissions)):

- `permissions.disableBypassPermissionsMode: "disable"` blocks allow-all/YOLO but does **not** block assisted mode (`/permissions assisted` or `/allow-all auto`).
- `permissions.disableAssistedPermissionsMode: true` blocks assisted mode but does **not** disable bypass mode. Set both to force manual approval.
- `permissions.defaultMode` (`"manual"`, `"assisted"`, or `"allow-all"`) picks the starting mode for new sessions; it is not a lock, an explicit permitted user choice wins, resumed sessions keep their saved mode, and an unavailable or blocked default falls back to manual approval. In the CLI it overrides the user's `defaultPermissionMode`.
- Managed `deny` and `ask` rules still apply in assisted mode.

### Granular operation permissions

`permissions.deny`, `permissions.ask`, and `permissions.allow` use **deny > ask > allow** precedence. In VS Code these rules apply to **Agent Host sessions only**. Once any managed source defines a rule (or an `allow` list), unmatched supported operations require approval. Managed `ask` rules require fresh one-time approval and cannot be satisfied by bypass mode or a prior grant; managed allowlists intersect across sources ([reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#permissions)).

Rules use `Shell(...)` (or compatibility alias `Bash(...)`) for commands, `Read(...)` for read/view paths, `Edit(...)`/`Write(...)` for write paths, and `Domain(...)` for network origins. Path selectors support globs and `//` filesystem, `/` workspace, `~/` home, and `./` current-directory roots. For example:

```json
{
  "permissions": {
    "deny": ["Shell(rm -rf *)", "Read(~/.ssh/**)", "Edit(//etc/**)"],
    "ask": ["Shell(git push *)", "Domain(api.github.com)"],
    "allow": ["Shell(npm test *)", "Read(/src/**)"]
  }
}
```

### Remote control

`remoteControl` governs sessions hosted on the managed device only. Set `mode` to `"disabled"` to block remote control, `"enabled"` to permit it unrestricted, or `"requireSSO"` to require the controlling client to be SSO-authorized for every listed organization:

```json
{
  "remoteControl": {
    "mode": "requireSSO",
    "githubDotComOrganizations": ["ORG-NAME"]
  }
}
```

### `sandbox` sub-properties
> **Official documentation**
> - [Enterprise managed settings reference: `sandbox`](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#sandbox)

`sandbox` restricts rather than defaults: force-on flags require `true` to enforce (`false`/omitted leaves user config alone), capability flags require `false` to prohibit, read/write and read-only path lists narrow user-configured grants, and denied path lists add to user-configured denials. Sub-properties: `enabled`, `failIfUnavailable` (fail closed instead of running unsandboxed), `allowBypass`, `addCurrentWorkingDirectory`, `sandboxMcpServers`, `sandboxLspServers`, `auth.git`/`auth.gh` (renamed from `gitAuth`/`ghAuth`; block token injection for Git/`gh` operations in the sandbox), `allowDevToolAccess` (block auto access to dev-tool configs/caches/registries — disabling can break authenticated package restores), `learningMode` (Windows only: `"deny"` default records blocked access; `"allow"` records and allows it, is accepted only via native Windows device management such as Intune/registry, is ignored in `managed-settings.json`, and a `"deny"` from any managed source wins), and `userPolicy` (`filesystem.readwritePaths`/`readonlyPaths`/`deniedPaths`, server-managed `network.allowOutbound`/`allowLocalNetwork`/`proxy`/`extraCaCertificates`, macOS `seatbelt.keychainAccess`). In VS Code, enforcement covers Agent Host's built-in sandbox only (not every chat session or terminal); from 1.140.0, `enabled: true` also removes the session sandbox toggle. A session-only bypass remains possible via a sandbox-bypass prompt (and `/sandbox disable` in the CLI) unless `allowBypass: false`.

**Network delivery matters:** CLI `allowedHosts` and `blockedHosts` (including IPv4/IPv6 CIDRs) are **user- or device-managed settings, not server-managed JSON fields**. Configure them separately using the [local sandbox network guide](https://docs.github.com/en/copilot/how-tos/cloud-and-local-sandboxes/configuring-local-sandbox-settings#configuring-network-settings). `*.example.com` excludes the root domain in an allowlist; user and managed allowlists combine restrictively. On Windows host rules/proxies rely on programs honoring proxy settings, so they do not block direct connections as on macOS/Linux ([managed reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#sandbox)).

**Linux local-network limitation (CLI and app):** `sandbox.userPolicy.network.allowLocalNetwork` cannot independently control local-network access for spawned processes under bubblewrap, including shell commands and local MCP/LSP servers. It still applies to in-process operations such as web requests and remote MCP connections. This limitation is distinct from outbound proxy/host-rule enforcement above ([local sandbox overview](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)).

**Extra CA certificates:** `sandbox.userPolicy.network.extraCaCertificates` is an array of absolute paths to additional public CA PEM files, used by Copilot CLI when the local proxy is active. Each file must be readable on every device where the policy applies and contain only CA:TRUE X.509 certificates (no private keys); a relative path, missing or unreadable file, private key, or non-CA certificate stops affected sandboxed launches that use the local proxy with an error naming the path. In contrast, a malformed managed value that is not an array of strings is **ignored with a warning**; do not assume malformed CA policy blocks launches ([managed reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#sandbox)). Server-managed, native MDM, and device-managed sources can all supply paths; they are added to personal CA paths, and users cannot remove administrator-set paths. Repository settings cannot set this key, and it must not be placed inside the `sandbox.overridable` wrapper. Restrict write access to managed CA files to administrators, because a trusted CA can vouch for any destination ([managed reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#sandbox)).

### `forceRemoteSettingsRefresh`
> **Official documentation**
> - [Enterprise managed settings reference: `forceRemoteSettingsRefresh`](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#forceremotesettingsrefresh)
> - [Deploying enterprise-managed settings](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/deploy-managed-settings)

Set `true` to require a fresh download of server-managed settings at startup in Copilot CLI, VS Code, and the Copilot app. In the CLI and app it skips the one-hour cache and blocks fallback to an older cached policy (a failed refresh leaves the policy unconfirmed, so affected operations are restricted); in VS Code, Copilot features are blocked until the refresh succeeds, so users need network at startup. To apply from first startup, deliver it via MDM-managed or file-based settings (a server-managed value only takes effect on subsequent startups after first receipt); policy helper scripts can't set it. In the Windows registry/macOS managed preferences, store it as the string `true`/`false`, not a DWORD or native Boolean.

### Sandbox minimum client versions
> **Official documentation**
> - [Enterprise managed settings reference: minimum client version enforcement for `sandbox`](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#minimum-client-version-enforcement-for-sandbox)

Adding `sandbox` to managed settings activates a minimum client-version gate: clients below the minimum version are **blocked from connecting to Copilot** until updated:

- VS Code 1.141.0
- Copilot CLI 1.0.93
- GitHub Copilot app 1.1.26

### `telemetry` capture controls
> **Official documentation**
> - [Enterprise managed settings reference: `telemetry`](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#telemetry)
> - [OpenTelemetry for Copilot](https://docs.github.com/en/copilot/concepts/enterprise/opentelemetry)
> - [Enterprise managed settings reference: telemetry capture controls](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#capture-controls)
> - [Monitoring agentic activity](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/monitor-agentic-activity)

`telemetry` sub-properties: `enabled`, `endpoint`, `protocol` (`http/json` or `http/protobuf`), `capture`, `captureContent` (legacy), `lockCaptureContent`, `serviceName`, `resourceAttributes`, `headers` (literal values; requires `endpoint` in the same object; use HTTPS for credentials). Managed values beat local settings, SDK config, and environment variables; if several managed sources define `telemetry`, the highest-precedence source supplies the whole object (no merging).

| `capture` class (all default `false`) | Captures |
|---|---|
| `identity` | Copilot account name (`user.name`, currently the GitHub login), OS account (`process.user.name`), machine name (`host.name`) |
| `prompts` | User/system/developer prompts and model input |
| `responses` | Assistant responses and supported reasoning content |
| `toolArguments` | Raw tool arguments, commands, schemas, and MCP server/plugin/hook identifiers |
| `toolOutput` | Tool results and execution error details |
| `policyDetail` | Unbounded policy detail such as raw sandbox filesystem paths |

`captureContent` is a legacy shorthand for all classes except `identity`; an explicit `capture` value wins for that class. `lockCaptureContent` doesn't govern identity. Fine-grained classes work in CLI, the Copilot app, and VS Code Agent Host sessions; VS Code's local agent harness supports only `identity` and legacy `captureContent`; that Local harness is deprecated in VS Code 1.146 and will be removed in February 2027, remaining available during the transition where organization policy permits ([changelog](https://github.blog/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027)). To attribute activity without collecting content, set only `capture.identity: true`. Captured content can include code, prompts, commands, and sensitive paths — enable only what an audit needs.

### Deployment methods
- **Server-managed (recommended, GA):** `copilot/managed-settings.json` in a `.github-private` repo. Only method that reaches **cloud agent**. Propagates in ~1 hr; client restart forces refresh.
- **MDM-managed:** Windows registry (`HKLM\SOFTWARE\Policies\GitHubCopilot`) or macOS managed preferences (`com.github.copilot`). Local clients only, not cloud agent.
- **File-based:** OS-specific JSON path (macOS `/Library/Application Support/GitHubCopilot/managed-settings.json`, Windows `%ProgramFiles%\GitHubCopilot\`, Linux `/etc/github-copilot/`). Local clients only. On macOS/Linux, CLI requires root ownership, no group/world-write, not a symlink — else rejected outright.

### Team overrides
> **Official documentation**
> - [Overriding managed settings for teams: supported keys](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/override-settings-for-teams#supported-keys)

`copilot/team-mappings.json` + `copilot/teams/*` let enterprise teams get different values for keys explicitly marked `{ "overridable": <VALUE> }` in the base file. Override-eligible keys: `model`, `autoTier`, and `fusionTier` (team files may only set more restrictive values for `autoTier`), `permissions.disableBypassPermissionsMode`, `permissions.deny`, `permissions.ask`, `permissions.allow`, `allowedMcpServers`, `deniedMcpServers`, `extraKnownMarketplaces`, `strictKnownMarketplaces`, `strictPluginOnlyCustomization`, and `sandbox` (the whole object must be wrapped — sub-properties can't be individually overridable). `enabledPlugins` is additive-only for teams (a team file adds plugins on top of the enterprise baseline, it doesn't replace it). Multi-team users generally get the least-restrictive combination of team values, still capped by platform-level decisions. Exceptions: a bypass-mode `"disable"` cannot be relaxed by a team; `strictPluginOnlyCustomization` category restrictions combine in the most-restrictive direction across teams after wrapped defaults are resolved, so one team's `false` cannot remove another team's restriction. Device and policy-helper restrictions also combine with the resolved server policy ([reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings)).

### Settings validation
> **Official documentation**
> - [Getting started with enterprise-managed settings: validate and check settings](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started#4-validate-and-check-the-settings)

For server-managed deployments, GitHub automatically validates `copilot/managed-settings.json`, `copilot/team-mappings.json`, and any referenced team-settings files. Configuration errors/warnings — identifying the affected file and JSON path — surface in the enterprise's **Agents** tab under "Copilot settings validation." If validation is temporarily unavailable, existing settings continue to apply.

### Malformed/unreachable policy behavior (fail-safe)
- Malformed JSON → treated as an **empty allowlist** (blocks all non-built-in MCP servers).
- If a policy layer can't be fetched, the client **retains the last enforced policy** — effective policy can only get *more* restrictive over time, never less.
