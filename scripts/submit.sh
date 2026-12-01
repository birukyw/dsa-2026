#!/usr/bin/env bash
# Tag HEAD as the submission for one assignment folder, push the tag,
# and print the links to hand in on Classroom.
#   usage: scripts/submit.sh 02-music-player
set -euo pipefail

dir="${1:?usage: $0 <assignment-folder>}"
dir="${dir%/}"
root="$(git rev-parse --show-toplevel)"

[[ -d "$root/$dir" ]] || { echo "no such folder: $dir" >&2; exit 1; }
[[ -z "$(git -C "$root" status --porcelain)" ]] || { echo "uncommitted changes; commit first" >&2; exit 1; }

git -C "$root" fetch --quiet origin
[[ "$(git -C "$root" rev-parse HEAD)" == "$(git -C "$root" rev-parse '@{u}')" ]] \
  || { echo "HEAD is not pushed; run: git push" >&2; exit 1; }

tag="submit-$dir"
sha="$(git -C "$root" rev-parse HEAD)"
git -C "$root" tag -a "$tag" -m "Submission: $dir" "$sha"
git -C "$root" push --quiet origin "$tag"

repo="$(gh repo view --json url -q .url)"
echo "tag:    $repo/tree/$tag/$dir"
echo "commit: $repo/tree/$sha/$dir"
