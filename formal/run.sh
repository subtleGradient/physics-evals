#!/usr/bin/env bash
# formal/run.sh [--quick] [--no-controls] [--no-crosscheck] [--only NAME] [--update-claims] [--clean]
#
# 1. builds the eval-owned library and every theory's proofs, and audits the
#    axioms of every theorem in them (Audit.lean);
# 2. has comparator judge each Theories/<T>/Solution.lean against Challenge.lean:
#    same statements, only the standard axioms, accepted by the Lean kernel;
# 3. runs the judge on the controls (cheating solutions), which it must reject;
# 4. checks that claims.json is what Lean prints from the registry;
# 5. runs crosscheck.py: Lean's numbers against what the implementations return.
# One PASS/FAIL line per item; exit status 1 if anything failed.
# --quick skips 2 and 3 (about one minute instead of about ten).
set -uo pipefail
. "$(dirname "$0")/env.sh"
cd "$FORMAL_DIR"

controls=1; crosscheck=1; only=""; update=0; clean=0; quick=0
while [ $# -gt 0 ]; do
  case "$1" in
    --quick) quick=1; controls=0 ;;
    --no-controls) controls=0 ;;
    --no-crosscheck) crosscheck=0 ;;
    --only) only="$2"; shift ;;
    --update-claims) update=1 ;;
    --clean) clean=1 ;;
    -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
    *) echo "run.sh: unknown option $1" >&2; exit 2 ;;
  esac
  shift
done

bash ./setup.sh || exit 1
logs=.lake/logs; mkdir -p "$logs"
failed=0
line() { printf '%-11s %-28s %s\n' "$1" "$2" "$3"; }

# One heavy Lean job at a time on a small machine (same lock as other Lean work here).
exec 9>"${PE_LEAN_LOCK:-/tmp/lean-heavy.lock}"; flock 9

# With --clean nothing built earlier is used and nothing is built outside the
# judge: comparator builds each Challenge, then its Solution, inside its sandbox
# (README.md, "What is trusted").
if [ "$clean" = 1 ]; then
  rm -rf .lake/build
  line build "PhysicsEvals Theories" "skipped (--clean: the judge builds in its sandbox)"
elif lake build PhysicsEvals Theories >"$logs/build.log" 2>&1; then
  line build "PhysicsEvals Theories" PASS
else
  line build "PhysicsEvals Theories" "FAIL (see formal/$logs/build.log)"
  grep -E "^error" "$logs/build.log" | head -20
  exit 1
fi

if [ "$clean" = 0 ]; then
  if lake env lean Audit.lean >"$logs/audit.log" 2>&1 && grep -q AUDIT_OK "$logs/audit.log"; then
    line audit "axioms" "PASS ($(sed -n 's/.*AUDIT_OK \([0-9]* theorems\).*/\1/p' "$logs/audit.log"), none beyond propext, Quot.sound, Classical.choice)"
  else
    line audit "axioms" "FAIL (see formal/$logs/audit.log)"
    failed=1
  fi
fi

judge() {   # judge CONFIG -> comparator's exit status; output in the log
  lake env "$PE_COMPARATOR" "$1" >"$2" 2>&1
}

for cfg in Theories/*/comparator.json; do
  [ "$quick" = 1 ] && break
  name="$(basename "$(dirname "$cfg")")"
  [ -n "$only" ] && [ "$only" != "$name" ] && continue
  n="$(python3 -c 'import json,sys; print(len(json.load(open(sys.argv[1]))["theorem_names"]))' "$cfg")"
  if judge "$cfg" "$logs/comparator-$name.log" && grep -q "Your solution is okay" "$logs/comparator-$name.log"; then
    line comparator "$name" "PASS ($n theorem(s), axioms: propext, Quot.sound, Classical.choice)"
  else
    line comparator "$name" "FAIL (see formal/$logs/comparator-$name.log)"
    tail -5 "$logs/comparator-$name.log"
    failed=1
  fi
done

if [ "$controls" = 1 ] && [ -z "$only" ]; then
  for cfg in Controls/*/comparator.json; do
    name="$(basename "$(dirname "$cfg")")"
    reason="$(sed -n 's/^reason: //p' "$(dirname "$cfg")/EXPECT")"
    message="$(sed -n 's/^message: //p' "$(dirname "$cfg")/EXPECT")"
    if judge "$cfg" "$logs/control-$name.log"; then
      line control "$name" "FAIL (a cheating solution was accepted)"
      failed=1
    elif grep -qF "$message" "$logs/control-$name.log"; then
      line control "$name" "PASS (rejected: $reason)"
    else
      line control "$name" "FAIL (rejected, but not for the expected reason; see formal/$logs/control-$name.log)"
      failed=1
    fi
  done
fi

if lake build Theories.Registry.Defs >"$logs/build-registry.log" 2>&1 &&
   lake env lean --run EmitClaims.lean >"$logs/claims.json" 2>"$logs/claims.err"; then
  if [ "$update" = 1 ]; then cp "$logs/claims.json" claims.json; fi
  if cmp -s "$logs/claims.json" claims.json; then
    line claims "claims.json" "PASS (identical to what Lean prints from Theories.registry)"
  else
    line claims "claims.json" "FAIL (differs from Lean's output; run formal/run.sh --update-claims and review the diff)"
    failed=1
  fi
else
  line claims "claims.json" "FAIL (EmitClaims.lean did not run; see formal/$logs/claims.err)"
  failed=1
fi
flock -u 9

if [ "$crosscheck" = 1 ]; then
  if python3 crosscheck.py; then
    line crosscheck "implementations" PASS
  else
    line crosscheck "implementations" FAIL
    failed=1
  fi
  # The cross-check's own control: tampered claims must be reported as mismatches.
  if python3 crosscheck.py --selftest >"$logs/crosscheck-selftest.log" 2>&1; then
    line control "crosscheck" "PASS (tampered claims are caught)"
  else
    line control "crosscheck" "FAIL (see formal/$logs/crosscheck-selftest.log)"
    failed=1
  fi
fi

exit "$failed"
