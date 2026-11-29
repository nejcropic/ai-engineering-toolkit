---
name: aet-audit
description: "Perform a read-only audit of AI configuration, duplicated context, overlapping plugins, skill discovery and agent settings."
---

# AI configuration and plugin audit

This workflow is read-only. Ask for the target client/version and approved configuration scope if needed. Do not install, update, disable or remove anything, run hooks, disclose secrets or change permissions.

1. Inspect authorized global, project and nested rules, relevant manifests, skills and agents. Distinguish installed files from actually discovered components; identify precedence only when documented or observed.
2. Find duplicate AET manual/plugin skills, duplicate rules, overlapping workflows (including Superpowers/Ponytail if installed), conflicting model settings, stale commands, unsafe permissions and unnecessary delegation or context. Cite exact evidence; similar names alone do not establish a conflict.
3. Classify findings as confirmed, possible or unverified. Explain correctness, cost, security or maintenance impact. Recommend a single workflow owner, preserving project-specific constraints and safeguards.
4. Return prioritized findings and proposed actions or a diff for separate approval. Include steps to verify discovery in a new session and benchmark relevant changes. Report inaccessible settings and uncertainty.

Use one agent unless a separate investigation is essential and authorized. Do not estimate token savings without measurements. Do not modify application code or configuration during this audit.
