---
layout: default
title: "Known Gaps to Verify"
nav_order: 14
permalink: /sections/known-gaps/
last_reviewed: 2026-12-10
---

# Known Gaps to Verify

Reviewed against official GitHub documentation on **December 10, 2026**.

## Verified answers

### Copilot app sandbox support

> **Official sources**
> - [Local sandboxing is generally available in Copilot](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available/)
> - [Enterprise managed settings reference: `sandbox`](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#sandbox)
> - [About local sandboxing](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)

GitHub announced that **local sandboxing** is generally available in Copilot CLI, the GitHub Copilot app, and VS Code Agent Host sessions. The managed settings reference lists `sandbox` as supported in the app. Availability does not imply VM/container isolation: the [current local sandbox overview](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes) describes lightweight OS containment and CLI built-in file tools outside OS enforcement. Managed settings support remains subject to the documented client requirements.

### Default policy for new features

> **Official documentation**
> - [Default availability for Copilot features and models](https://docs.github.com/en/copilot/concepts/enterprise/default-availability)

The [October 22 changelog](https://github.blog/changelog/2026-10-22-global-default-for-copilot-features-generally-available/) announced that enforcement would roll out gradually through **October 26**, with timing varying per enterprise. The rollout applies the selected default once to eligible GA features that remain **Unconfigured**; explicit choices are preserved, and previews stay opt-in. The current [default availability page](https://docs.github.com/en/copilot/concepts/enterprise/default-availability) now describes the policy's behavior without the former "not currently active" wording. For a specific enterprise, check its AI Controls to confirm the policy and eligible feature settings.

### GitHub-verified MCP connectors and governance

> **Official documentation**
> - [MCP server usage in your company](https://docs.github.com/en/copilot/concepts/enterprise/mcp-management)
> - [Copilot connectors](https://docs.github.com/en/copilot/concepts/customizations/copilot-connectors)

The policy interactions are now documented. Connectors require **Editor preview features** and **MCP servers in Copilot** to be enabled. On clients that enforce the relevant controls, **Registry only** blocks connectors, and an `allowedMcpServers` allowlist must include their URLs; a matching `deniedMcpServers` entry still blocks them. These details resolve the prior question about registry and allowlist interactions; check the supported surfaces because enforcement varies by client.

### Copilot Memory policy coverage and dreaming

> **Official sources**
> - [About GitHub Copilot Memory](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory)
> - [Supported surfaces for policies](https://docs.github.com/en/copilot/reference/supported-surfaces-for-policies)
> - [Managing Copilot Memory for an enterprise, organization, or repository](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator)

The Memory guide says repository facts are supported in code review, while user-level preferences are not; Slack and Teams sessions started through Copilot cloud agent follow cloud-agent behavior. The policy reference explicitly limits VS Code support to Local Agent Host sessions with the app's Memory setting enabled, and app support to accounts where Memory is available. The guide lists GitHub Mobile as a Memory surface; its policy coverage remains unclear (see open questions). Dreaming is a separate control in the **Memory** policy section, and its repository scope follows the Memory repository-access selection.

### `strictPluginOnlyCustomization` value format

> **Official sources**
> - [Control where GitHub Copilot customizations come from](https://github.blog/changelog/2026-11-16-control-where-github-copilot-customizations-come-from)
> - [Enterprise managed settings reference: `strictPluginOnlyCustomization`](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#strictpluginonlycustomization)

The reference documents the value format: `true` restricts all five categories (`skills`, `agents`, `hooks`, `mcp`, `extensions`), `false` or omitted adds no restriction, and an array restricts only the listed categories. Wrapping the value in `{ "overridable": VALUE }` lets enterprise-team, organization, and organization-team settings replace the enterprise default; restrictions from overlapping sources combine after those defaults resolve. **VS Code Agent Host support is explicitly confirmed in the narrative**, although the support table omits the key. Other clients remain unspecified; do not infer support or lack of support from that omission.

## Open questions

### Copilot CLI's `allow-auto-only` bypass setting

The [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#restricting-the-allow-all-options) documents `permissions.disableBypassPermissionsMode: "allow-auto-only"` to block full allow-all while permitting assisted permissions. The [enterprise managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#disablebypasspermissionsmode) does not document this value. Confirm server/team-file validation and support outside Copilot CLI before adding it to the shared managed settings generator; do not infer cross-client support from the CLI reference.

### JetBrains managed default model

The [October 10 JetBrains announcement](https://github.blog/changelog/2026-10-10-new-controls-and-chat-improvements-in-copilot-for-jetbrains/) says JetBrains supports enterprise-managed default models, but the current [managed settings support table](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings) marks `model` unsupported for JetBrains. Confirm which versions and session types enforce the default before relying on it; neither source establishes how to reconcile the contradiction.

### Server-to-server authentication for Copilot SDK apps

> **Official documentation**
> - [Server-to-server authentication (GA)](https://github.blog/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/)
> - [Reviewing audit logs for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/review-audit-logs)

Generally available since December 3, 2026 (preview users need no setup changes): GitHub Apps installed on organizations can make Copilot SDK requests without a signed-in user. Requests are attributed and billed to the organization that owns the app installation; that organization's model policies, budgets, and spending controls apply. AI usage CSV reports identify the app through `app_client_id`. The post does not specify whether these requests appear in audit logs.

### Copilot Memory policy on GitHub Mobile

The [Memory guide](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory) lists GitHub Mobile as a supported surface, but the [policy surfaces reference](https://docs.github.com/en/copilot/reference/supported-surfaces-for-policies) does not list mobile separately. Confirm whether the account/app policy coverage described there also governs Memory use in GitHub Mobile.

### Copilot Memory user-preference rule for users licensed by multiple organizations

> **Official sources**
> - [About GitHub Copilot Memory: what determines whether Memory is used](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory)
> - [Managing Copilot Memory for an enterprise, organization, or repository](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator)

The two official pages disagree for a user who holds Copilot licenses from more than one organization. The concept guide says user-level preferences are allowed if **any** of those organizations enables them, unless an enterprise policy blocks them. The administrator guide says the **most restrictive** user-memory policy applies, so preferences are not used unless **all** of those organizations allow them. Neither page reconciles the difference. Until GitHub clarifies, do not promise either outcome; to guarantee preferences are off for such users, disable them at every licensing organization or at the enterprise. Both pages agree that repository-level facts have separate controls, and that a user with multiple licenses must select a default billing entity before new memories can be stored.

### VS Code sandbox grants and relayed password prompts

> **Official source**
> - [GitHub Copilot in VS Code, November 2026 releases](https://github.blog/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/)

The release describes approval-dropdown grants (session, workspace, or user) when sandbox bypass is enabled, and private routing of password prompts. It does not say whether `allowBypass: false` also removes these grants and the retry behavior, which relayed sessions can't carry a prompt response, or whether these grants apply outside VS Code. Do not assume managed settings control them until the behavior is confirmed.

### Complete managed-settings validation error catalog

> **Official documentation**
> - [Getting started with enterprise-managed settings: validate and check settings](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started#4-validate-and-check-the-settings)

The guide confirms that validation checks `copilot/managed-settings.json`, `copilot/team-mappings.json`, and team files referenced by the mappings. It says each issue identifies the affected file and JSON path and is shown as an error or warning, but does not provide a complete list of error/warning codes. Review reported issues; update this guidance if GitHub publishes a fuller reference.

### GitHub Copilot in JetBrains Air

> **Official source**
> - [GitHub Copilot is now available in JetBrains Air](https://github.blog/changelog/2026-11-03-github-copilot-is-now-available-in-jetbrains-air/)

The announcement says Air administrators can disable Copilot with an Air governance policy, but does not say which GitHub organization policies or managed-settings controls are enforced for local or cloud tasks started through Air. Air analytics do not include Copilot usage, Air cannot set Copilot spending limits, and users cannot choose which personal or organization plan an individual task uses. Do not assume Air’s policy covers the same controls as GitHub’s Copilot policies.

### Copilot in Xcode's built-in coding assistant

> **Official source**
> - [GitHub Copilot is now available in Xcode's coding assistant](https://github.blog/changelog/2026-11-04-github-copilot-is-now-available-in-xcodes-coding-assistant/)

The built-in Xcode coding assistant is in public preview starting with Xcode 27.3 beta and supports all Copilot plans; it is separate from the existing Copilot for Xcode extension. The announcement does not explain which enterprise policies or managed-settings controls apply to this integration.

### GitHub Copilot in JetBrains cloud sandbox and remote access previews

> **Official source**
> - [GitHub Copilot in JetBrains, Ignite releases](https://github.blog/changelog/2026-11-17-github-copilot-in-jetbrains-ignite-releases/)

The Nov 17 JetBrains release adds **cloud sandbox** and **remote access** (opt-in, so Copilot chats can be reached from other clients such as VS Code and the Copilot app), both in public preview and rolling out in phases. The announcement does not say which enterprise policies or managed settings govern these preview features in JetBrains. Review the plan's policies and the [managed settings client table]({{ '/sections/managed-settings/#supported-keys' | relative_url }}) before enabling them broadly.

### GitHub Copilot in JetBrains Automation and Foundry models

> **Official source**
> - [Automation and more in GitHub Copilot for JetBrains](https://github.blog/changelog/2026-11-30-automation-and-more-in-github-copilot-for-jetbrains/)

The Nov 30 JetBrains release adds **Automation** (scheduled tasks, public preview) and **Microsoft Foundry and Azure OpenAI models** in the Copilot agent. The announcement does not say which enterprise policies or managed settings govern scheduled tasks or these model sources. Review the plan's policies and model settings before enabling them broadly.

### Azure DevOps integration in the Copilot app

> **Official source**
> - [GitHub Copilot app, Microsoft Ignite releases](https://github.blog/changelog/2026-11-17-github-copilot-app-microsoft-ignite-releases/)
> - [Managing Azure DevOps work with the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/manage-azure-devops-work)

**Partially answered by current documentation:** the integration remains public preview and off by default under **Settings** > **Experimental**; cloud sessions are unavailable for Azure DevOps repositories. Business and Enterprise users must have the **GitHub Copilot app policy** enabled. Azure DevOps permissions govern access, and the integration provides **no selected-repository restriction setting** or separate integration audit log; actions appear under the signed-in user's name ([docs](https://docs.github.com/en/copilot/how-tos/github-copilot-app/manage-azure-devops-work)).

**Still unconfirmed:** whether an integration-specific enterprise policy or managed setting can enable or disable Azure DevOps independently of the app policy. Do not equate the user-level experimental toggle with centralized enforcement; use the documented app-policy prerequisite and Azure DevOps permissions while this narrower question remains open ([docs](https://docs.github.com/en/copilot/how-tos/github-copilot-app/manage-azure-devops-work)).

### Issue artifacts in GitHub Issues

> **Official sources**
> - [Issue artifacts are now generally available](https://github.blog/changelog/2026-12-10-issue-artifacts-ga/)
> - [Using artifacts with issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/using-artifacts-with-issues)

The December 10 announcement says issue artifacts are generally available for GitHub Free, GitHub Team, and GitHub Enterprise Cloud on GitHub.com, with GitHub Enterprise Server support planned for version 3.25 and data-residency support planned for early 2027. The current documentation still says the feature is in **public preview** and lists availability only for GitHub.com and GitHub Enterprise Cloud. Artifacts are durable content attached to an issue, can be shared by URL, keep a version history, and can be created by agents through the GitHub MCP server, GitHub CLI, or REST API. HTML artifacts open in source view. Selecting **Preview** runs the HTML in a restricted sandbox; user-provided code may send its contents to external sites. Review the source and preview only artifacts from trusted sources. The documentation does not describe an organization or enterprise policy that enables, disables, or restricts artifacts, and it does not say whether artifact creation, edits, or deletions appear in audit logs. Until GitHub documents these controls, do not assume an enterprise control applies, and do not assume Enterprise Server or data-residency availability.

### GitHub Desktop 4.0 Copilot-assisted commits and per-account identity

> **Official sources**
> - [GitHub Desktop 4.0: Copilot-assisted and per-account commits](https://github.blog/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/)
> - [Committing changes with GitHub Copilot in GitHub Desktop](https://docs.github.com/en/desktop/making-changes-in-a-branch/committing-changes-with-github-copilot-in-github-desktop)

Copilot-assisted commits let a user select changes, after which Copilot plans, splits, and creates focused commits with generated messages. The announcement says the feature is available on all GitHub Copilot plans. The **Copilot in GitHub Desktop** setting must be enabled for the account and may be managed by an organization or enterprise. If the repository's account lacks access, Desktop can use another signed-in account that has access. A separate control specifically for assisted commits has not been verified. Separately, each account can set its own commit name and email for repositories assigned to it, and sharing those identities with external Git applications is opt-in. Do not assume per-account identities satisfy an enterprise authorship requirement.
