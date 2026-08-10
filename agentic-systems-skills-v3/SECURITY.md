# Security Policy

Agent Skills are executable influence: even a Markdown-only skill can steer a model toward tools, files, networks, or external actions. Skills that bundle scripts add conventional software supply-chain risk.

## Threat model

Review for:

- prompt injection hidden in skill/reference content;
- credential or secret exfiltration;
- network access not required by the skill's purpose;
- shell/subprocess execution and command injection;
- filesystem access outside the intended workspace;
- symlink/path traversal;
- destructive or irreversible actions;
- misleading tool/agent metadata treated as trusted policy;
- state replay or duplicated side effects;
- sensitive trace/log retention;
- dependency confusion or unpinned high-risk dependencies.

## Repository controls

- skill names and resource paths are validated;
- symlinks inside skills are rejected;
- resource references cannot escape the skill directory;
- the installer validates names and stages copies before replacement;
- static scanning detects common secret forms and destructive commands;
- scripts bundled inside skills are separately flagged for network, shell, environment, and system-path access;
- routing/composition tests prevent a security-control skill from being silently displaced by a neighboring concern.

Static scanning is a heuristic, not proof of safety. Review executable skill resources manually before trust, especially from third parties.

## Runtime guidance

Use least privilege, sandbox unfamiliar code/content, separate read from write capabilities, bind approvals to concrete actions, re-check authorization on resumed long-running tasks, and verify post-state after external mutations. Treat remote tool annotations, returned text, and remote-agent descriptions as untrusted unless their issuer and integrity are trusted.

## Reporting

For a suspected vulnerability, open a private security report through GitHub Security Advisories rather than publishing exploit details in a public issue.
