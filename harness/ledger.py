"""Eras, sectors, claims and badges: what the board says beyond pass and fail.

eras       every eval carries the year its effect was first established by measurement ('discovered') and the year of
           the measurement it scores ('year'); the board files it under the first and shows, for each row, how
           much of each age of physics it answers and passes.
sectors    every eval names the sectors of physics a calculation of its answer needs; an eval that needs two
           or more in one calculation is 'cross-sector': the only kind that can tell a unified theory from a
           union of sector theories.
claims     what a theory says about things no eval here tests (faster than light, dimensions, entanglement,
           what must exist unseen).  Declarations from its manifest, not scores.
badges     playful superlatives, each computed from the numbers by a stated rule.
"""
import math

ERAS = [
    ("before 1800", None, 1799, "mechanics and gravitation"),
    ("1800-1899", 1800, 1899, "electricity, light and heat"),
    ("1900-1929", 1900, 1929, "quanta and relativity"),
    ("1930-1974", 1930, 1974, "nuclei and particles"),
    ("1975-today", 1975, None, "precision and cosmology"),
]
SECTORS = ("gravity", "electromagnetism", "quantum", "thermal", "nuclear", "particle", "cosmology")
# An eval is cross-sector when its sectors span two of these domains: the domains are the seams of the status quo.
# Quantum electrodynamics is one theory, so 'quantum' with 'electromagnetism' is not a crossing; a white dwarf
# (quantum matter in its own gravity), the black-body spectrum (quanta and heat) and primordial abundances are.
DOMAIN = {"gravity": "spacetime", "cosmology": "spacetime", "electromagnetism": "fields", "quantum": "fields",
          "particle": "fields", "nuclear": "fields", "thermal": "statistical"}


def crosses(sectors):
    return len({DOMAIN.get(sector, sector) for sector in (sectors or [])}) >= 2


def dated(spec):
    """The year an eval is filed under: when the effect it asks about was first established by measurement ('discovered'),
    or, for an eval that does not say, the year of the measurement it scores ('year')."""
    found = spec.get("discovered")
    return found if isinstance(found, (int, float)) else spec.get("year")


def era_of(year):
    if not isinstance(year, (int, float)):
        return None
    for name, first, last, _ in ERAS:
        if (first is None or year >= first) and (last is None or year <= last):
            return name
    return None


def eras_of_row(name, results, eval_ids, counted, specs):
    """{era: {evals, answered, PASS (firm), matched, available, closeness}} over the counted evals of each era."""
    table = {era[0]: {"evals": 0, "answered": 0, "PASS": 0, "matched": 0.0, "available": 0.0} for era in ERAS}
    table["cross-sector"] = {"evals": 0, "answered": 0, "PASS": 0, "matched": 0.0, "available": 0.0}
    for eval_id in eval_ids:
        if eval_id not in counted:
            continue
        spec = specs[eval_id]
        groups = [era_of(dated(spec))]
        if crosses(spec.get("sectors")):
            groups.append("cross-sector")
        cell = results.get((name, eval_id))
        for group in groups:
            if group is None:
                continue
            entry = table[group]
            entry["evals"] += 1
            if cell is None:
                continue
            score = cell["score"]["all"]
            entry["available"] += score.get("available_bits") or 0.0
            if score["verdict"] in ("PASS", "PARTIAL", "TENSION", "FAIL"):
                entry["answered"] += 1
                entry["matched"] += score.get("matched_bits") or 0.0
                entry["PASS"] += score["verdict"] == "PASS" and not score.get("marginal")
    for entry in table.values():
        entry["closeness"] = entry["matched"] / entry["available"] if entry["available"] > 0 else 0.0
    return table


def normal_claims(manifest):
    """The manifest's claims block with the keys the page expects; None where the theory says nothing."""
    claims = manifest.get("claims") or {}
    if not isinstance(claims, dict):
        return None
    unseen = [item for item in (claims.get("unseen") or []) if isinstance(item, dict) and item.get("name")]
    shares = [item.get("share_of_energy_budget") for item in unseen if isinstance(item.get("share_of_energy_budget"), (int, float))]
    dimensions = claims.get("dimensions") if isinstance(claims.get("dimensions"), dict) else {}
    return {
        "declared": bool(claims),
        "ftl": claims.get("ftl"), "entanglement": claims.get("entanglement"),
        "space": dimensions.get("space"), "time": dimensions.get("time"),
        # A theory with no statement about the energy budget of the universe (an atomic model, a mass relation) says
        # 'energy_budget: not addressed': its unseen share is unknown, not zero.
        "unseen": unseen,
        "unseen_share": (None if str(claims.get("energy_budget", "")).strip().lower() == "not addressed"
                         else float(sum(shares)) if shares else (0.0 if claims and not unseen else None)),
        "untested_predictions": [str(item) for item in (claims.get("untested_predictions") or [])],
        "unexplained": [str(item) for item in (claims.get("unexplained") or [])],
        "source": claims.get("source") or claims.get("note"),
    }


def badges(rows, reference):
    """[{badge, theory, why}]: superlatives with their rule and number.  Fixtures, parts of the status quo and
    engineering libraries are not eligible (the status quo itself is)."""
    eligible = [row for row in rows if row["kind"] not in ("fixture", "status-quo-part", "engineering") and not row.get("superseded_by")]
    awarded = []

    def award(badge, candidates, key, why, largest=True):
        candidates = [row for row in candidates if key(row) is not None and not (isinstance(key(row), float) and math.isnan(key(row)))]
        if not candidates:
            return
        best = (max if largest else min)(candidates, key=key)
        awarded.append({"badge": badge, "theory": best["theory"], "why": why(best)})

    def versus(row):
        return row.get("versus_reference") or {}

    def bits(row):
        return (row.get("complexity") or {}).get("description_bits")

    def own(row):
        """Firm passes of the row's own that could have failed and that the status quo lacks (for the status quo: its unqualified passes)."""
        return int(versus(row).get("distinct_firm_pass", 0) or 0)

    def passes(count):
        return f"{count} firm pass" + ("" if count == 1 else "es")

    def leaves(row):
        """What a row that 'posits nothing unseen' itself lists as unexplained: the first entry, so that the badge does
        not read as if nothing were missing (MOND's own review concedes a factor of two of mass in clusters)."""
        listed = (row.get("claims") or {}).get("unexplained") or []
        if not listed:
            return ""
        text = listed[0].split(" (")[0]                                # the entry without its reference
        return "; it leaves unexplained: " + (text if len(text) <= 160 else text[:157] + "...")

    def mark(row):
        return "; a row built in this repository" if row.get("built_here") else ""

    def claimed(row):
        """The unseen ingredients the theory's own source claims: not those a row borrows with another theory's
        background (the dark sector of a borrowed cosmology) and not those a critic inferred ('claimed_by')."""
        listed = (row.get("claims") or {}).get("unseen") or []
        return [item for item in listed if str(item.get("claimed_by", "row")).lower() == "row"
                and "borrowed" not in (str(item.get("name", "")) + " " + str(item.get("note", ""))).lower()]

    def scifi(row):
        claims = row.get("claims") or {}
        if not claims.get("declared"):
            return None
        extra = max(0, (claims.get("space") or 3) - 3) + max(0, (claims.get("time") or 1) - 1)
        return 2 * (claims.get("ftl") == "allowed") + extra + len(claimed(row))

    def firm(row):
        return int(row.get("counted_PASS", 0) or 0)

    def mostly_own(row):
        """Fewer than half of the row's answers are someone else's (the reference: none).  A union of other rows is not."""
        if row["theory"] == reference:
            return True
        answers = int(versus(row).get("answers", 0) or 0)
        return answers > 0 and int(versus(row).get("imported_answers", 0) or 0) < 0.5 * answers

    own_answers = [row for row in eligible if mostly_own(row)]
    award("least likely to get you fired if you pretend to believe it", own_answers, firm,
          lambda row: f"most firm passes among rows whose answers are mostly their own: {firm(row)}")
    answered = [row for row in eligible if versus(row).get("answers", 0) >= 10 and row["theory"] != reference]
    award("most boring", answered, lambda row: versus(row).get("identical", 0) / max(1, versus(row).get("answers", 0)),
          lambda row: f"{versus(row).get('identical', 0)} of its {versus(row).get('answers', 0)} answers are identical to the status quo's")
    award("least boring", answered, lambda row: versus(row).get("better", 0) + versus(row).get("same", 0) + versus(row).get("worse", 0),
          lambda row: f"{versus(row).get('better', 0) + versus(row).get('same', 0) + versus(row).get('worse', 0)} of its answers differ from the status quo's: "
                      f"{versus(row).get('worse', 0)} with a worse verdict, {versus(row).get('same', 0)} with the same, {versus(row).get('better', 0)} with a better one "
                      f"({versus(row).get('better_unqualified', 0)} of the better ones without a qualifier such as in-sample or marginal)")
    declared = [row for row in eligible if scifi(row) is not None]
    award("most real-world sci-fi", declared, scifi,
          lambda row: f"its manifest lists {'faster-than-light influence allowed, ' if (row['claims'].get('ftl') == 'allowed') else ''}"
                      f"{row['claims'].get('space') or 3}+{row['claims'].get('time') or 1} dimensions and {len(claimed(row))} unseen ingredient{'' if len(claimed(row)) == 1 else 's'} of its own")
    award("least sci-fi", [row for row in declared if scifi(row) == 0 and mostly_own(row)], lambda row: (own(row), firm(row)),
          lambda row: f"no faster-than-light influence, no extra dimension, nothing unseen; {passes(firm(row))}, {own(row)} of them its own and not the status quo's{leaves(row)}{mark(row)}")
    passing = [row for row in own_answers if firm(row) >= 5 and bits(row)]
    award("easiest to explain at a cocktail party", passing, bits,
          lambda row: f"shortest description among rows with five or more firm passes and mostly their own answers: {bits(row) / 1000:.0f} kbit, {passes(firm(row))}"
                      + (f", {versus(row)['unqualified_firm_pass']} of them with no flag on how the answer was produced (in-sample, marginal and the like)"
                         if "unqualified_firm_pass" in versus(row) and row["theory"] != reference else "") + mark(row), largest=False)
    award("hardest to explain at a cocktail party", [row for row in eligible if bits(row)], bits,
          lambda row: f"longest description of any theory on the board: {bits(row) / 1000:.0f} kbit")
    award("best value", [row for row in eligible if bits(row) and own(row) > 0], lambda row: own(row) / (bits(row) / 1000.0),
          lambda row: f"{passes(own(row))} of its own that the status quo lacks, for {bits(row) / 1000:.0f} kbit of description{mark(row)}")
    iou = [row for row in eligible if (row.get("claims") or {}).get("unseen_share") is not None]
    # Shares within one point of the largest are a tie (the difference is a fitted H0, not a different claim); a tie goes
    # to the reference row, then to the row with more firm passes.
    largest = max((row["claims"]["unseen_share"] for row in iou), default=0.0)
    award("biggest IOU", [row for row in iou if row["claims"]["unseen_share"] > largest - 0.01], lambda row: (row["theory"] == reference, firm(row)),
          lambda row: f"{100 * row['claims']['unseen_share']:.0f}% of the energy budget is something it posits and nobody has seen"
                      + (f" (a tie with {sum(1 for other in iou if other is not row and other['claims']['unseen_share'] > largest - 0.01)} rows that take over the same dark sector; the tie goes to the reference)"
                         if any(other is not row and other['claims']['unseen_share'] > largest - 0.01 for other in iou) else ""))
    award("pays cash", [row for row in iou if row["claims"]["unseen_share"] == 0.0 and mostly_own(row)], lambda row: (own(row), firm(row)),
          lambda row: f"posits nothing unseen; {passes(firm(row))}, {own(row)} of them its own and not the status quo's{leaves(row)}{mark(row)}")
    award("most falsified", eligible, lambda row: row.get("counted_FAIL", row.get("FAIL", 0)),
          lambda row: f"{row.get('counted_FAIL', row.get('FAIL', 0))} fails on counted evals")
    award("most imported", answered, lambda row: (versus(row).get("imported_answers", 0) / max(1, versus(row).get("answers", 0)), versus(row).get("answers", 0)),
          lambda row: f"{versus(row).get('imported_answers', 0)} of its {versus(row).get('answers', 0)} answers are someone else's")
    cross = [row for row in eligible if (row.get("eras") or {}).get("cross-sector", {}).get("evals")]
    award("most unified, so far", [row for row in cross if row["eras"]["cross-sector"].get("own_PASS", 0) > 0], lambda row: row["eras"]["cross-sector"].get("own_PASS", 0),
          lambda row: f"firm passes on {row['eras']['cross-sector'].get('PASS', 0)} of the {row['eras']['cross-sector']['evals']} evals that need two sectors in one calculation, "
                      f"{row['eras']['cross-sector'].get('own_PASS', 0)} of them with no flag on how the answer was produced; still separate theories used together{mark(row)}")
    return awarded
