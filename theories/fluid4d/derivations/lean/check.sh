#!/usr/bin/env bash
# check.sh [--selftest]
#
# Builds the Fluid4D library and audits what its theorems rest on.  Exit status 0 only if
#   1. every file elaborates with no error and no warning (lake build --wfail);
#   2. the library declares no axiom, and no declaration of a Fluid4D.* module (generated and
#      private ones included) depends on sorryAx or on any axiom other than propext,
#      Classical.choice, Quot.sound (Audit.lean, using Lean's own collectAxioms);
#   3. every theorem named in Audit.lean was printed by '#print axioms' with an allowed list;
#   4. the sources contain none of: sorry, admit, axiom, native_decide, implemented_by, unsafe,
#      extern, opaque (a text scan, as a second line of defence).
# With --selftest it first shows that step 2 is a test: a theorem resting on a hidden 'sorry'
# and a theorem resting on a hidden axiom are added, and the audit must reject each.
#
# Offline use: the built Mathlib of the owner's repository is reused READ-ONLY through the
# symlink .lake/packages; when the landrun binary of this repository is present the build runs
# under Landlock and cannot write anywhere except this directory and /tmp.
#
#   FLUID4D_LAKE_PACKAGES   built lake packages (default: ~/Uploads/02_asymmetric-tensor-repo/lake/packages)
#   LEAN_NUM_THREADS        default 2
#   LEAN_CHECK_LOCK         default /tmp/lean-heavy.lock (shared with other heavy Lean jobs)
#   FLUID4D_NO_SANDBOX=1    do not use landrun
set -euo pipefail
HERE="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
cd "$HERE"
die() { printf 'check.sh: %s\n' "$*" >&2; exit 1; }

# ---------------------------------------------------------------- toolchain
if ! command -v lake >/dev/null 2>&1 && [ -f "$HOME/lean-env.sh" ]; then . "$HOME/lean-env.sh"; fi
command -v lake >/dev/null 2>&1 || die "lean and lake are not on PATH (offline here: . ~/lean-env.sh)"
want="$(sed 's/.*://; s/^v//' lean-toolchain)"
have="$(lean --version | sed -n 's/.*version \([0-9.]*\).*/\1/p')"
[ "$want" = "$have" ] || die "lean-toolchain wants $want, PATH has $have"
export MATHLIB_NO_CACHE_ON_UPDATE=1
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
unset ELAN_TOOLCHAIN ELAN_HOME 2>/dev/null || true

# ---------------------------------------------------------------- packages (read-only reuse)
PKG="${FLUID4D_LAKE_PACKAGES:-$HOME/Uploads/02_asymmetric-tensor-repo/lake/packages}"
if [ ! -e .lake/packages ]; then
  [ -f "$PKG/mathlib/.lake/build/lib/lean/Mathlib.olean" ] ||
    die "no built Mathlib under $PKG; set FLUID4D_LAKE_PACKAGES, or with a network: lake exe cache get"
  mkdir -p .lake && ln -s "$PKG" .lake/packages
fi
[ -f .lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean ] || die ".lake/packages has no built Mathlib"
pinned="$(sed -n 's/^rev = "\(.*\)"/\1/p' lakefile.toml)"
actual="$(git -C .lake/packages/mathlib rev-parse HEAD)"
[ "$pinned" = "$actual" ] || die "Mathlib in .lake/packages is at $actual, lakefile.toml pins $pinned"

# ---------------------------------------------------------------- sandbox
sandbox=()
landrun="${PE_LANDRUN:-}"
if [ -z "$landrun" ] && [ -x "$HERE/../../../../tools/landrun" ]; then landrun="$(readlink -f "$HERE/../../../../tools/landrun")"; fi
if [ -n "$landrun" ] && [ -z "${FLUID4D_NO_SANDBOX:-}" ]; then
  sandbox=("$landrun" --rox / --rwx "$HERE" --rw /tmp --rw /dev
           --env PATH --env HOME --env LEAN_NUM_THREADS --env MATHLIB_NO_CACHE_ON_UPDATE --)
  echo "[check] sandbox: landrun; lake can write only under $HERE and /tmp"
else
  echo "[check] sandbox: none"
fi
echo "[check] lean $have; Mathlib $actual"

out="$HERE/.lake/check"; mkdir -p "$out"
exec 9>"${LEAN_CHECK_LOCK:-/tmp/lean-heavy.lock}"
flock 9

allowed_re='^(propext|Classical\.choice|Quot\.sound)$'

# ---------------------------------------------------------------- optional: the audit is a test
selftest_clean() { rm -f Fluid4D/SelfTestBad.lean .lake/build/lib/lean/Fluid4D/SelfTestBad.* .lake/build/ir/Fluid4D/SelfTestBad.* "$out/AuditBad.lean"; }
if [ "${1:-}" = "--selftest" ]; then
  trap selftest_clean EXIT
  n=0
  for body in 'private theorem hidden : (2 : ℝ) + 2 = 5 := by sorry' 'private axiom hidden : (2 : ℝ) + 2 = 5'; do
    n=$((n + 1))
    selftest_clean
    printf 'module\n\npublic import Fluid4D.River\n\n@[expose] public section\n\nnamespace Fluid4D.SelfTest\n\n%s\n\ntheorem looks_fine : (2 : ℝ) + 2 = 5 := hidden\n\nend Fluid4D.SelfTest\n' "$body" > Fluid4D/SelfTestBad.lean
    "${sandbox[@]}" lake build Fluid4D.SelfTestBad > "$out/selftest$n.build" 2>&1 || { cat "$out/selftest$n.build"; die "selftest $n: the planted file did not build"; }
    { echo 'import Fluid4D.SelfTestBad'; grep -v '^#print axioms' Audit.lean; } > "$out/AuditBad.lean"
    if "${sandbox[@]}" lake env lean "$out/AuditBad.lean" > "$out/selftest$n.out" 2>&1; then
      cat "$out/selftest$n.out"; die "selftest $n: the audit ACCEPTED a planted '$body'"
    fi
    grep -q 'AUDIT_FAIL' "$out/selftest$n.out" && grep -q 'Fluid4D.SelfTest.looks_fine' "$out/selftest$n.out" ||
      { cat "$out/selftest$n.out"; die "selftest $n: the audit failed, but not by naming the planted theorem"; }
    echo "[check] selftest $n: audit rejects a theorem resting on: $body"
  done
  selftest_clean
  trap - EXIT
fi

# ---------------------------------------------------------------- 1. build
if ! "${sandbox[@]}" lake build --wfail Fluid4D > "$out/build.log" 2>&1; then
  cat "$out/build.log"; die "lake build failed (errors or warnings)"
fi
tail -n 1 "$out/build.log" | sed 's/^/[check] /'

# ---------------------------------------------------------------- 2. and 3. axioms
if ! "${sandbox[@]}" lake env lean Audit.lean > "$out/audit.raw" 2>&1; then
  cat "$out/audit.raw"; die "axiom audit failed"
fi
flock -u 9
# Lean wraps long messages; join continuation lines so that each theorem is on one line.
grep -v '^\[landrun:' "$out/audit.raw" |
  awk '/^ /{printf "%s", $0; next} {if (NR > 1) printf "\n"; printf "%s", $0} END{printf "\n"}' > "$out/audit.out"
cat "$out/audit.out"
grep -q '^AUDIT_OK' "$out/audit.out" || die "audit printed no AUDIT_OK line"
if grep -q 'sorryAx' "$out/audit.out"; then die "sorryAx appears in the audit output"; fi
count=0
while read -r name; do
  line="$(grep -F "'$name' " "$out/audit.out" || true)"
  [ -n "$line" ] || die "no '#print axioms' output for $name"
  case "$line" in
    *"does not depend on any axioms"*) ;;
    *"depends on axioms: ["*)
      list="${line#*depends on axioms: [}"; list="${list%]*}"
      for ax in ${list//,/ }; do
        [[ "$ax" =~ $allowed_re ]] || die "$name depends on the axiom $ax"
      done ;;
    *) die "cannot read the axiom line of $name: $line" ;;
  esac
  count=$((count + 1))
done < <(sed -n 's/^#print axioms //p' Audit.lean)
[ "$count" -gt 0 ] || die "Audit.lean names no theorem"

# ---------------------------------------------------------------- 4. text scan
if grep -nE '\b(sorry|admit|native_decide|implemented_by|unsafe|extern)\b|^[[:space:]]*(private |protected )?(axiom|opaque)\b' Fluid4D.lean Fluid4D/*.lean; then
  die "forbidden token in the sources (lines above)"
fi

echo "CHECK_OK: $count named theorems, each on a subset of [propext, Classical.choice, Quot.sound]; no sorry; no added axiom"
