# Read-only instruction and plugin conflict audit

Target client/version: [value]. Project and approved configuration roots: [paths]. Optional plugins: [names/versions].

Inspect only authorized configuration files, native discovery evidence, skill descriptions, agent roles and plugin manifests. Do not run hooks, install plugins, disclose secrets, broaden permissions or edit anything.

1. List active global, project and nested instructions with scope; distinguish discovered files from merely present files. Identify native precedence only when documented or observed.
2. Flag duplicate skill/agent names, duplicated mandatory rules, overlapping planning/review/testing workflows, incompatible model settings, contradictory requirements and unexpected executable hooks or permission changes. Cite exact paths and excerpts; do not infer conflicts from names alone.
3. Classify each finding as confirmed, possible or not verifiable. Describe impact (correctness, cost, security or maintainability), and recommend a single workflow owner or minimal change. Preserve mandatory project constraints and safety checks.
4. Return a proposed diff or precise action list for approval, not applied changes. Specify how to verify in a new session and what to benchmark. Report inaccessible configuration and remaining uncertainty.

Do not claim exact token savings or semantic conflict detection from static filenames alone.
