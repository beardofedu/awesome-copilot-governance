---
layout: default
title: "Content & Suggestion Controls"
nav_order: 8
permalink: /sections/content-controls/
last_reviewed: 2026-11-30
---

# Content & Suggestion Controls

### Content exclusion
> **Official documentation**
> - [Excluding content from GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot)
> - [Supported surfaces for Copilot policies](https://docs.github.com/en/copilot/reference/supported-surfaces-for-policies)
> - [Content exclusion for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion)

- Prevents specified files/paths from being used as Copilot context (fnmatch-style patterns, e.g. `*.cfg`, `/scripts/**`).
- Configurable at repo level (and org/enterprise scope for broader reach). Repository administrators can exclude content only for organization-owned repositories they administer; organization-level rules apply to users who hold a Copilot seat from that organization, while enterprise-level rules apply to all Copilot users in the enterprise.
- Excluded files get no inline suggestions, don't inform suggestions or responses elsewhere, and aren't reviewed by Copilot code review.
- **Agents:** when a Copilot agent runs in an IDE, in Copilot CLI, or in the GitHub Copilot app, content exclusion blocks access to excluded files through Copilot tools and checks identifiable file paths in commands and scripts before running them, but may not detect indirect file access. Treat it as a guardrail, not a substitute for operating-system permissions or other access controls.
- **Limitations to flag in training:** content exclusion isn't a filesystem security boundary, isn't guaranteed to be respected by third-party MCP servers or clients, and doesn't apply to symbolic links or repositories on remote filesystems. Copilot may still use semantic information supplied indirectly by the IDE (type information, hover definitions, build configuration). Per-IDE support for inline suggestions versus chat and agent differs; check the [availability table](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion#availability-of-content-exclusion). Changes can take up to 30 minutes to reach IDEs that have already loaded the settings.

### Suggestions matching public code
> **Official documentation**
> - [Code suggestions](https://docs.github.com/en/copilot/concepts/completions/code-suggestions)
> - [Finding matching public code](https://docs.github.com/en/copilot/how-tos/get-code-suggestions/find-matching-code)

- Org/enterprise policy: **Block** (suppress ~150+ char matches to public code) vs **Allow** (show with code-reference/license transparency).
- One of the "most-restrictive-wins" policies across multi-org licensing — org-level setting overrides individual user preference when managed.
