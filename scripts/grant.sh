#!/usr/bin/env bash
# © 2026 Ahmet Alper Yontar. Manual grant (when no ACCESS_TOKEN secret is set).
# Usage: scripts/grant.sh <issue-number> [gtea] [agent-simit] [susam] [kor] [tunga]
set -euo pipefail
R=${ACCESS_REPO:-aayontar/tools-access}; OWNER=${TOOLS_OWNER:?set TOOLS_OWNER to the organization that owns the tool repositories}
N=$1; shift
U=$(gh issue view "$N" --repo "$R" --json author -q .author.login)
LINKS=""
for repo in "$@"; do
  gh api -X PUT "repos/$OWNER/$repo/collaborators/$U" -f permission=pull >/dev/null
  LINKS="$LINKS
- **$repo**: accept the invitation at https://github.com/$OWNER/$repo/invitations"
done
gh issue comment "$N" --repo "$R" --body "Thank you @$U, access is on its way:
$LINKS

Please cite the tool(s) as given in each repository's CITATION.cff and do not share the code or your access."
gh issue edit "$N" --repo "$R" --add-label granted --remove-label pending
gh issue close "$N" --repo "$R" --reason completed
