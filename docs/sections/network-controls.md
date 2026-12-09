---
layout: default
title: "Network-Level Controls"
nav_order: 9
permalink: /sections/network-controls/
last_reviewed: 2026-12-09
---

# Network-Level Controls

### Copilot allowlist reference (what to permit if you run a restrictive proxy)
> **Official documentation**
> - [Copilot allowlist reference](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)

Use `gh api meta -q '.domains | .website, .copilot'` to pull current wildcard domains; also allow apex `github.com` separately. Includes a dedicated [cloud-agent allowlist section]({{ '/sections/cloud-agent/#network-firewall' | relative_url }}).

The `/meta` query doesn't cover everything. Per the reference, also allow these separately (marked "Not included" in `/meta`):
- **Cloud sessions in the browser** use secure WebSockets (TCP 443) to Azure Web PubSub. Allow the specific `production-copilot-host*.webpubsub.azure.com` hostnames listed in the reference rather than `*.webpubsub.azure.com`, and make sure your proxy, VPN, or security software passes WebSocket traffic in both directions; allowing ordinary HTTPS doesn't confirm this works. On GHE.com, find your enterprise's Web PubSub hostname in the browser's developer tools or ask GitHub Support. These rules are separate from the cloud environment firewall.
- **Usage metrics report downloads** use `copilot-reports.github.com`, with fallback hosts `copilot-reports-*.b01.azurefd.net` and `usagereports*.blob.core.windows.net`.
- **GHE.com** needs `*.SUBDOMAIN.ghe.com` and `SUBDOMAIN.ghe.com` (replace SUBDOMAIN with your enterprise slug). Individual services such as `copilot-proxy.SUBDOMAIN.ghe.com` have dedicated endpoints there. Allow `origin-tracker.githubusercontent.com` if you use public code detection. Client experimentation (`default.exp-tas.com`) is disabled on GHE.com, and Individual-plan routing isn't supported; other GitHub.com-only hosts aren't required there.

**Copilot voice features (CLI and Copilot app):** these run a speech-to-text model locally through Foundry Local, but query the model catalog and download models over outbound requests. Behind a restrictive proxy, also allow `https://ai.azure.com` (model catalog), `https://api.catalog.azureml.ms` (region detection for downloads), `https://*.api.azureml.ms` (regional catalog endpoints) and `https://amlwlrt4*.blob.core.windows.net` (model downloads from regional Azure Blob Storage; the wildcard matches the regional storage accounts, and the account depends on the Azure region closest to the user) ([source](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)). If you block these hosts, voice features can't fetch their model; the docs don't state how the features behave in that case.

### Subscription-based network routing (block non-enterprise Copilot plans at the firewall)
> **Official documentation**
> - [Manage network access for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/manage-network-access)

Allow only `*.business.githubcopilot.com` / `*.enterprise.githubcopilot.com`; block `*.individual.githubcopilot.com` — stops employees from using personal Copilot Pro/Free accounts on the corporate network. Requires min client versions. Don't allowlist the plan-agnostic `*.githubcopilot.com` if you use this routing. `*.enterprise.githubcopilot.com` serves both Copilot Enterprise and the Copilot access billing model, so blocking it blocks both ([allowlist reference](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)).

### Package firewall (public preview)
> **Official documentation**
> - [GitHub package firewall in public preview](https://github.blog/changelog/2026-10-20-github-package-firewall-in-public-preview/)

Sits between endpoints such as Actions runners and coding agents and upstream package registries, inspecting metadata requests and package downloads. Enterprise policy controls today: a configurable cooldown period, GitHub Advisory Database malware/vulnerability checks, and supply-chain checks such as attestation downgrades. Endpoints must be configured to route through the firewall. Public preview for GitHub Enterprise Cloud (including data residency), npm only, free during preview and metered at GA ([changelog](https://github.blog/changelog/2026-10-20-github-package-firewall-in-public-preview/)). This is separate from the Copilot cloud agent firewall.

### IP allow lists
> **Official documentation**
> - [Restricting network traffic with an IP allow list](https://docs.github.com/en/enterprise-cloud@latest/admin/configuring-settings/hardening-security-for-your-enterprise/restricting-network-traffic-to-your-enterprise-with-an-ip-allow-list)

**Important gap to teach:** IP allow lists do **not** restrict "Copilot features that do not require directly fetching private/organizational data" — so this is not a complete Copilot access gate by itself.

### SAML SSO enforcement
> **Official documentation**
> - [Enforcing SAML SSO for your organization](https://docs.github.com/en/enterprise-cloud@latest/organizations/managing-saml-single-sign-on-for-your-organization/enforcing-saml-single-sign-on-for-your-organization)

Gates all access (including Copilot) behind IdP session; composes with IP allow lists.
