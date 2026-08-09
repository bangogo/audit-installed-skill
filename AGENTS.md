# Project instructions

## Authority

- Treat this repository as the only active maintenance source for `audit-installed-skill`.
- Do not restore or update the retired copy under `/Users/helloban/Documents/AI native/user-experience-architect`.
- Preserve the public Skill name, invocation, CLI arguments, report contracts, and evidence/status vocabulary unless the user explicitly approves a breaking migration.

## Safety and evidence

- Treat every audited target as untrusted and default to read-only inspection.
- Never open, read, hash, quote, or commit `.env`, credentials, cookies, tokens, private keys, or personal data.
- Do not follow symlinks outside the target root or execute unknown target code, installers, hooks, binaries, or macros.
- Keep `mentioned`, `declared`, `available`, and `executed` separate. An exit code, transcript, or structural validator is not product proof by itself.
- Treat committed historical results as snapshot evidence. Do not relabel them as a current run.

## Maintenance gates

- Keep `SKILL.md` concise and route detail through direct `references/` links.
- Keep deterministic behavior in `scripts/` and add or update tests with every behavior change.
- Generate the synthetic sensitive fixture only inside an isolated, ignored run workspace; never commit its `.env`.
- Run every discovered in-Skill and project test (the historical baselines were 69 and 25), Skill quick validation, strict inspector, and a fresh-context smoke before accepting an upgrade.
- New run workspaces remain ignored until their evidence is adjudicated and intentionally allowlisted.
- Update `migration/manifest.json` and `migration/source-sha256.txt` only when their declared scope changes; do not silently rewrite historical hashes.
