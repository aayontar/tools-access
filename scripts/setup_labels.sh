#!/usr/bin/env bash
# © 2026 Ahmet Alper Yontar. One-time: create the labels the form and workflow use (needs gh, logged in as the owner).
set -euo pipefail
R=${1:-aayontar/tools-access}
gh label create access-request --repo "$R" --color 1f6b3d --description "Registration via the form" --force
gh label create pending        --repo "$R" --color d9a441 --description "Waiting for the owner" --force
gh label create granted        --repo "$R" --color 14284b --description "Access given" --force
gh label create needs-info     --repo "$R" --color b5462f --description "Form incomplete" --force
