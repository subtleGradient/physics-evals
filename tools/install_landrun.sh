#!/usr/bin/env bash
# Install the Landlock sandbox wrapper used to keep theories away from the data.
# landrun: https://github.com/Zouuup/landrun  (needs Linux >= 5.13 with Landlock)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$here/bin"
bundle="${PE_LANDRUN_BUNDLE:-$HOME/Uploads/24_landrun-sandbox-sources}"
if [ -x "$bundle/landrun-linux-amd64/landrun" ]; then
  cp "$bundle/landrun-linux-amd64/landrun" "$here/bin/landrun"
elif [ -d "$bundle/landrun" ] && command -v go >/dev/null; then
  (cd "$bundle/landrun" && CGO_ENABLED=0 go build -mod=vendor -o "$here/bin/landrun" ./cmd/landrun)
elif command -v go >/dev/null; then
  GOBIN="$here/bin" go install github.com/zouuup/landrun/cmd/landrun@latest
else
  echo "No landrun bundle and no Go toolchain. Theories will run unsandboxed and be flagged." >&2
  exit 1
fi
chmod +x "$here/bin/landrun"
"$here/bin/landrun" --version
