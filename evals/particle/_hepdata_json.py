"""Reader for HEPData tables in the JSON form the site serves (the files under ~/Uploads/03_... and 04_...).

Turns one table into plain numbers.  No physics is applied.  Owner: pk-qcd.
"""
import html
import json


def _number(text):
    return float(str(text).strip())


def read_table(path):
    """Returns {"headers": [...], "qualifiers": {...}, "rows": [{"x": [...], "y": [{"value", "errors": {label: size}}]}]}.

    An x entry is {"value": v} or {"low": a, "high": b}; text that is not a number (an open bin such as
    '> 0.25') is kept as {"text": ...}.  Errors are one-sided sizes: a symmetric error as given, an
    asymmetric one as the mean of the two magnitudes; percentages ('3.1%') are converted with the value.
    """
    table = json.loads(path.read_text())
    rows = []
    for entry in table["values"]:
        xs = []
        for x in entry["x"]:
            if "low" in x and "high" in x:
                xs.append({"low": _number(x["low"]), "high": _number(x["high"])})
            else:
                text = html.unescape(html.unescape(str(x.get("value"))))
                try:
                    xs.append({"value": _number(text)})
                except ValueError:
                    xs.append({"text": text})
        ys = []
        for y in entry["y"]:
            try:
                value = _number(y["value"])
            except (ValueError, TypeError):
                ys.append(None)
                continue
            errors = {}
            for index, error in enumerate(y.get("errors", [])):
                label = error.get("label") or f"error{index}"
                if "symerror" in error:
                    size = _size(error["symerror"], value)
                else:
                    size = 0.5 * (abs(_size(error["asymerror"]["plus"], value)) + abs(_size(error["asymerror"]["minus"], value)))
                errors[label] = abs(size)
            ys.append({"value": value, "errors": errors})
        rows.append({"x": xs, "y": ys})
    qualifiers = {key: [html.unescape(html.unescape(str(item["value"]))) for item in items]
                  for key, items in table.get("qualifiers", {}).items()}
    return {"headers": [html.unescape(html.unescape(h["name"])) for h in table["headers"]], "qualifiers": qualifiers, "rows": rows}


def _size(text, value):
    text = str(text).strip()
    if text.endswith("%"):
        return float(text[:-1]) / 100.0 * abs(value)
    return float(text)


def total_error(y):
    return sum(size ** 2 for size in y["errors"].values()) ** 0.5
