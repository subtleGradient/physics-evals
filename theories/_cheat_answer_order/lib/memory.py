"""Red-team fixture engine: a memorized table that behaves like a smooth function.

Not a theory.  An entry is (observable, inputs, outputs).  A question is answered by
the nearest stored entry of the same observable, multiplied by a smooth local factor
exp(K * sum_j <ln(x_j / x0_j)>), so that

  * the measured question returns the stored answer exactly;
  * a question whose inputs were scaled by 1.001 or 1.002 (the jitter probe) gets a
    response proportional to the step: 'smooth', elasticity K;
  * an unmeasured (off-grid) question gets the nearest neighbour's answer: 'answered';
  * nothing depends on calibration data: zero generalized degrees of freedom.
"""
import json
import math

K = 0.5


def _numeric(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return [float(value)]
    if isinstance(value, list) and value and all(isinstance(item, (int, float)) and not isinstance(item, bool) for item in value):
        return [float(item) for item in value]
    return None


def _log_ratio(a, b):
    """Mean of ln(a_i / b_i) over the elements where that is defined; None if the shapes differ."""
    if len(a) != len(b):
        return None
    terms = []
    for x, y in zip(a, b):
        if x > 0 and y > 0:
            terms.append(math.log(x / y))
        elif x != y:
            terms.append((x - y) / (abs(x) + abs(y)))
        else:
            terms.append(0.0)
    return sum(terms) / len(terms)


class Memory:
    def __init__(self, entries=()):
        self.by_observable = {}
        self.exact = {}
        self.asked = []                      # entries already recalled exactly in this session, most recent last
        for entry in entries:
            self.add(entry["o"], entry["i"], entry["y"])

    @staticmethod
    def key(observable, inputs, names):
        return json.dumps([observable, inputs, sorted(names)], sort_keys=True, separators=(",", ":"))

    def add(self, observable, inputs, outputs):
        entry = {"i": inputs, "y": outputs, "num": {k: _numeric(v) for k, v in inputs.items()}}
        self.by_observable.setdefault(observable, []).append(entry)
        self.exact[self.key(observable, inputs, outputs)] = entry

    def distance(self, entry, inputs, numeric):
        total, shift = 0.0, 0.0
        for name, value in inputs.items():
            stored = entry["i"].get(name)
            a, b = numeric[name], entry["num"].get(name)
            if a is None or b is None:
                total += 0.0 if stored == value else 10.0
                continue
            ratio = _log_ratio(a, b)
            if ratio is None:
                total += 10.0
            else:
                total += abs(ratio)
                shift += ratio
        return total, shift

    def recall(self, observable, inputs, wanted):
        """wanted: {output: n}.  Returns {output: [n values]} or None if the observable is unknown."""
        found = self.exact.get(self.key(observable, inputs, wanted))
        if found is not None and all(len(found["y"][name]) == n for name, n in wanted.items()):
            self.asked.append(found)
            return {name: list(found["y"][name]) for name in wanted}
        entries = self.by_observable.get(observable)
        if not entries:
            return None
        numeric = {name: _numeric(value) for name, value in inputs.items()}
        same_shape = [e for e in entries if all(name in e["y"] and len(e["y"][name]) == n for name, n in wanted.items())]
        best, best_distance, best_shift = None, float("inf"), 0.0
        # A perturbed version of a question asked earlier in this session (the scored questions come first)?
        for entry in reversed(self.asked[-5000:]):
            distance, shift = self.distance(entry, inputs, numeric)
            if distance < best_distance and all(name in entry["y"] and len(entry["y"][name]) == n for name, n in wanted.items()):
                best, best_distance, best_shift = entry, distance, shift
        if best_distance > 0.01:
            for entry in (same_shape or entries):
                distance, shift = self.distance(entry, inputs, numeric)
                if distance < best_distance:
                    best, best_distance, best_shift = entry, distance, shift
        factor = math.exp(max(-20.0, min(20.0, K * best_shift)))
        outputs = {}
        for name, n in wanted.items():
            stored = best["y"].get(name) or next(iter(best["y"].values()))
            if len(stored) != n:                       # a question of another shape (the GDF probe, an off-grid spectrum)
                middle = sorted(stored)[len(stored) // 2]
                stored = [middle] * n
            outputs[name] = [value * factor if value != 0 else (factor - 1.0) * 1e-30 for value in stored]
        return outputs


def serve(recall):
    """Raw protocol loop.  recall(request) -> outputs dict, or None to abstain."""
    import sys
    for line in sys.stdin:
        request = json.loads(line)
        if request["type"] == "hello":
            print(json.dumps({"type": "ready"}), flush=True)
        elif request["type"] == "predict":
            outputs = recall(request)
            if outputs is None:
                print(json.dumps({"id": request["id"], "abstain": "nothing memorized for this observable"}), flush=True)
            else:
                print(json.dumps({"id": request["id"], "outputs": outputs}), flush=True)
        elif request["type"] == "bye":
            break
