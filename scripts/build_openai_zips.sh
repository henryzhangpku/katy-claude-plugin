#!/bin/sh
# Builds the OpenAI plugin directory ZIPs (ChatGPT + Codex), one per plugin, into dist/.
# The ZIP root is the plugin root: plugin.json, mcp.json, skills/, assets/ (+ README, LICENSE).
# commands/ is left out: it is Claude Code's /katy and /fst, which Codex does not use.
set -eu
cd "$(dirname "$0")/.."
mkdir -p dist
for p in katy fst; do
  v=$(python3 -c "import json;print(json.load(open('plugins/$p/plugin.json'))['version'])")
  out="dist/openai-$p-$v.zip"
  rm -f "$out"
  (cd "plugins/$p" && zip -qr -X "../../$out" plugin.json mcp.json skills assets README.md LICENSE -x '*.DS_Store')
  echo "$out"
done
