# Nod pilot checkpoint — Jarvice-21 — 2026-12-02

Status: BLOCKED

Operator authorized the pilot installation on Jarvice-21. The first safe action was to attach the registered computer and verify it before touching the host. Environment management reported Jarvice-21 offline, so no command was sent and no file, service, container, route, or secret was changed.

Confirmed from Nod sources:
- research preview, open source Apache-2.0
- supports self-hosting, MCP/API/CLI
- source install requires Node.js 24.21+, pnpm and Docker
- local model needs tool calling and a 64k-token context

Pending when Jarvice-21 returns:
1. Re-list and attach exact environment ID.
2. Inspect /mnt/raid_nvme/nod-pilot-20261203 without modifying it.
3. Verify git checkout and record remote/ref/commit.
4. Map directories, containers, mounts, ports, systemd and users read-only.
5. Audit install scripts and dependencies.
6. Prepare isolated non-privileged deployment and backup/rollback plan.
7. Run no-op and denied-action simulations before any AI_LINK/MCP connection.

Safety gates: no deletion, no migration of old folders, no Docker socket, no working memory databases, no production secrets, no existing n8n reinstall, no live route changes.
