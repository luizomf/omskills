#!/usr/bin/env bash
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$(mktemp -d)"
FAKE_HOME="$(mktemp -d)"
trap 'rm -rf "$DEST" "$FAKE_HOME"' EXIT

mkdir -p "$FAKE_HOME/.claude" "$FAKE_HOME/.pi/agent"

HOME="$FAKE_HOME" "$REPO/scripts/link-skills.sh" >/dev/null
for default_dest in .agents/skills .claude/skills .pi/agent/skills; do
  [ -L "$FAKE_HOME/$default_dest/to-spec" ] || {
    echo "error: default installation did not use ~/$default_dest" >&2
    exit 1
  }
  case "$(readlink "$FAKE_HOME/$default_dest/to-spec")" in
    /*)
      echo "error: installer created an absolute skill link in ~/$default_dest" >&2
      exit 1
      ;;
  esac
done
HOME="$FAKE_HOME" "$REPO/scripts/link-skills.sh" --check >/dev/null

export OMSKILLS_DEST="$DEST"

ln -s "$REPO/skills/caveman" "$DEST/manual-optional"
"$REPO/scripts/link-skills.sh" >/dev/null
"$REPO/scripts/link-skills.sh" --check >/dev/null
[ -L "$DEST/manual-optional" ] || {
  echo "error: manual link outside the managed state was removed" >&2
  exit 1
}

expected="$(jq '.skills | length' "$REPO/.codex-plugin/plugin.json")"
actual="$(find "$DEST" -type l | wc -l | tr -d ' ')"
expected_with_optional="$((expected + 1))"
[ "$actual" = "$expected_with_optional" ] || {
  echo "error: expected $expected managed links plus one optional link, found $actual" >&2
  exit 1
}

ln -s "$REPO/skills/retired-example" "$DEST/stale-managed"
echo "stale-managed" >> "$DEST/.omskills-managed-links"
"$REPO/scripts/link-skills.sh" >/dev/null
[ ! -L "$DEST/stale-managed" ] || {
  echo "error: stale managed link was not removed" >&2
  exit 1
}

external="$(mktemp -d)"
trap 'rm -rf "$DEST" "$FAKE_HOME" "$external"' EXIT
ln -s "$external" "$DEST/external-link"
"$REPO/scripts/link-skills.sh" >/dev/null
[ "$(readlink "$DEST/external-link")" = "$external" ] || {
  echo "error: external symlink was modified" >&2
  exit 1
}

"$REPO/scripts/link-skills.sh" >/dev/null
[ -L "$DEST/manual-optional" ] || {
  echo "error: manual optional skill link was removed" >&2
  exit 1
}

rm "$DEST/to-spec"
ln -s "$external" "$DEST/to-spec"
if "$REPO/scripts/link-skills.sh" >/dev/null 2>&1; then
  echo "error: installer replaced an external symlink at an active skill name" >&2
  exit 1
fi
[ "$(readlink "$DEST/to-spec")" = "$external" ] || {
  echo "error: installer modified an external symlink at an active skill name" >&2
  exit 1
}
rm "$DEST/to-spec"
"$REPO/scripts/link-skills.sh" >/dev/null

rm "$DEST/to-spec"
mkdir "$DEST/to-spec"
if "$REPO/scripts/link-skills.sh" >/dev/null 2>&1; then
  echo "error: installer accepted a non-symlink collision" >&2
  exit 1
fi
[ -d "$DEST/to-spec" ] || {
  echo "error: installer removed a non-symlink collision" >&2
  exit 1
}

echo "linker tests ok"
