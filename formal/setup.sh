#!/usr/bin/env bash
# One-time, idempotent provisioning of the git-ignored parts of formal/:
#   .lake/packages   Mathlib and its dependencies, already built (never rebuilt here)
#   .tools/comparator  the comparator judge and lean4export, built from source
# Changes no tracked file.  Needs no network when the offline bundle is present.
set -euo pipefail
. "$(dirname "$0")/env.sh"
cd "$FORMAL_DIR"

command -v lake >/dev/null 2>&1 || { echo "setup: no 'lake' on PATH (install Lean $(cat lean-toolchain), or set PE_LEAN_ENV to a script that does)" >&2; exit 1; }
want="$(sed 's/.*://; s/^v//' lean-toolchain)"
have="$(lean --version | sed -n 's/.*version \([0-9.]*\).*/\1/p')"
[ "$want" = "$have" ] || { echo "setup: lean-toolchain wants $want, PATH has $have" >&2; exit 1; }

mkdir -p .lake
if [ ! -e .lake/packages ]; then
  found=""
  for cand in "$PE_LAKE_PACKAGES" "$HOME/Uploads/02_asymmetric-tensor-repo/lake/packages" \
              "${AT_REPO:-/nonexistent}/.lake/packages"; do
    if [ -n "$cand" ] && [ -f "$cand/mathlib/.lake/build/lib/lean/Mathlib.olean" ]; then found="$cand"; break; fi
  done
  if [ -n "$found" ]; then
    ln -s "$found" .lake/packages
    echo "setup: .lake/packages -> $found (shared, read-only use)"
  else
    cat >&2 <<'EOF'
setup: no built Mathlib found.  Either
  online :  lake exe cache get          (downloads Mathlib's build for the pinned revision)
  offline:  PE_LAKE_PACKAGES=/path/to/packages bash formal/setup.sh
            where packages/ holds the revisions of lake-manifest.json with Mathlib built
            (cp -a the pinned sources there, then 'lake exe cache unpack' with
            MATHLIB_CACHE_DIR pointing at the .ltar files).
EOF
    exit 1
  fi
fi

if [ ! -x "$PE_COMPARATOR" ] || [ ! -x "$COMPARATOR_LEAN4EXPORT" ]; then
  if [ ! -d "$PE_COMPARATOR_DIR" ]; then
    [ -d "$PE_COMPARATOR_SRC" ] || { echo "setup: comparator sources not found at $PE_COMPARATOR_SRC (leanprover/comparator 865edc1; set PE_COMPARATOR_SRC)" >&2; exit 1; }
    mkdir -p "$(dirname "$PE_COMPARATOR_DIR")"
    cp -a "$PE_COMPARATOR_SRC" "$PE_COMPARATOR_DIR"
  fi
  echo "setup: building comparator and lean4export"
  (cd "$PE_COMPARATOR_DIR" && lake build lean4export comparator >/dev/null)
fi

[ -x "$PE_LANDRUN" ] || { echo "setup: no landrun at $PE_LANDRUN (run tools/install_landrun.sh, or set PE_LANDRUN)" >&2; exit 1; }
echo "setup: ok (lean $have, comparator, landrun)"
