# Access to GTeA, Agent Simit, SUSAM, KOR and TUNGA

© 2026 Ahmet Alper Yontar.

Five research tools, free for research, teaching and personal use, with citation. The first four are
Claude plugins on open data; TUNGA is a Python package with a Claude plugin and a desktop window:

- **GTeA**: techno-economic analysis of biofuels and biomass, incl. biomethane and hydrothermal routes.
- **Agent Simit**: hydrogen-combustion literature, open data and kinetic-mechanism ranking.
- **SUSAM**: sustainable aviation fuel cost, carbon intensity, routes, traffic and policy.
- **KOR**: fuel switching and combustion properties for any fuel and oxidizer.
- **TUNGA**: multi-mechanism combustion reliability engine (ensemble answers with spread, data
  comparison, 2D flame images); runs on your own computer with Cantera and your own mechanisms.

A user guide for all five is linked from https://aayontar.github.io/tools. To get access, register once:

1. Sign in to GitHub.
2. Open **[New access request](../../issues/new?template=access-request.yml)** and fill in the short form
   (name, institution, position, country, tool(s), intended use; ORCID optional).
3. You receive an invitation to the private repository of each tool you chose. Accept it, then clone
   the repository or download the Claude plugin (and, for TUNGA, the Windows installer files) from its
   Releases page.

The request is **public**: do not write an e-mail address or other private data in it. Your
registration is used only to give access, to see who uses the tools and to follow citations; comment
on your issue to have it deleted.

## Licence in short

- Free for research, teaching and personal purposes; cite the tool in any work that uses it
  (see `CITATION.cff` in each repository).
- Copying, redistribution, modified versions and commercial use need written permission.
- Do not share the code or your access.

## For the owner

- One-time setup: put `gtea`, `agent-simit`, `susam`, `kor` and `tunga` as private repositories in a GitHub organization
  (only organization repositories can give read-only access) and set the repository variable
  `TOOLS_OWNER` here to that organization's name; create this public repository
  (`aayontar/tools-access`) with these files; run `scripts/setup_labels.sh`.
- Automatic grant (optional): add a repository secret `ACCESS_TOKEN`, a fine-grained personal
  access token of the owner limited to the repositories `gtea`, `agent-simit`, `susam`, `kor` and `tunga` with
  "Administration: Read and write". Without it every request waits as `pending` and you grant with
  `scripts/grant.sh <issue> gtea agent-simit susam kor tunga` (only the tools asked for). A tool whose
  repository does not exist yet, or is missing from the token, falls back to `pending`.
- Registry: `python3 scripts/export_registry.py` writes `registry.csv` (who, where, which tool, why).
- Community contributions from registered users: allow forking of the private repositories
  (Settings → General → "Allow forking") so they can open pull requests.
