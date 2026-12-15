# Source me:  . formal/env.sh
# Puts Lean 4.35.0 (lean, lake) on PATH and names the tools run.sh needs.
# Every path can be overridden from the environment.
FORMAL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
export FORMAL_DIR
if ! command -v lake >/dev/null 2>&1; then
  # offline bundle layout (see README.md, "Setting up")
  if [ -f "${PE_LEAN_ENV:-$HOME/lean-env.sh}" ]; then . "${PE_LEAN_ENV:-$HOME/lean-env.sh}"; fi
fi
: "${PE_LANDRUN:=$FORMAL_DIR/../tools/bin/landrun}"
: "${PE_COMPARATOR_SRC:=$HOME/Uploads/23_lean-comparator-sources/comparator}"
: "${PE_COMPARATOR_DIR:=$FORMAL_DIR/.tools/comparator}"
: "${PE_LAKE_PACKAGES:=}"
export PE_LANDRUN PE_COMPARATOR_SRC PE_COMPARATOR_DIR PE_LAKE_PACKAGES
export COMPARATOR_LANDRUN="$PE_LANDRUN"
export COMPARATOR_LEAN4EXPORT="$PE_COMPARATOR_DIR/.lake/packages/lean4export/.lake/build/bin/lean4export"
export PE_COMPARATOR="$PE_COMPARATOR_DIR/.lake/build/bin/comparator"
export MATHLIB_NO_CACHE_ON_UPDATE=1
: "${LEAN_NUM_THREADS:=3}"; export LEAN_NUM_THREADS
