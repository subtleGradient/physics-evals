#!/usr/bin/env python3
"""Which uploaded folders became evals and theory rows, and which uploaded files nothing in the repository mentions.

    python3 tools/uploads_coverage.py              the mechanical columns of docs/UPLOADS_COVERAGE.md as Markdown
    python3 tools/uploads_coverage.py --json       the same as JSON, with the full lists of unmentioned files
    python3 tools/uploads_coverage.py --all        every folder under the uploads root, not only the ones new in session 3
    python3 tools/uploads_coverage.py --before C   a folder is new if no tracked file at commit C names it and the folder
                                                   was last changed after C was made
                                                   (default: the parent of the commit that added docs/SESSION3_CONVENTIONS.md)

What is mechanical and what is not.  This script finds names: a folder counts as used by an eval, a data source or a
theory when a tracked text file under that eval's, source's or theory's directory contains the folder's name.  An eval
also counts when it reads a file data/<source>/<file> and that file, or the line of the source's PROVENANCE.md that
names that file, contains the folder's name.  A file counts as mentioned when its basename occurs anywhere in the tracked
text of the repository, or when an arXiv number in its name does (src__1011.3495.pdf is mentioned by 'arXiv:1011.3495').
Names shared by many files (001_Table-1.json, README.md) count as mentioned as soon as one of them is; for HEPData the
per-record column of the JSON output ('parts', named by the record number) is the better guide.  Why something was read and not used is not mechanical:
that column of the document is written by hand from the READMEs and PROVENANCE files.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPLOADS = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads")))
TEXT_LIMIT = 8_000_000                                              # a tracked file larger than this is data, not prose
BIG_FOLDER = 5000                                                   # folders with more files are code dumps: names are matched as whole words only
SELF = ("docs/UPLOADS_COVERAGE.md",)                                # this document lists file names; it must not count as a mention


def git(*arguments):
    return subprocess.run(["git", "-C", str(ROOT), *arguments], check=True, capture_output=True, text=True).stdout


def tracked_text():
    """{path: text} of every tracked file that reads as text."""
    out = {}
    for name in git("ls-files").splitlines():
        if name in SELF:
            continue
        path = ROOT / name
        try:
            if path.stat().st_size > TEXT_LIMIT:
                continue
            raw = path.read_bytes()
        except OSError:
            continue
        if b"\0" in raw[:4096]:
            continue
        out[name] = raw.decode("utf-8", errors="replace")
    return out


def base_commit():
    added = git("log", "--diff-filter=A", "--format=%H", "--", "docs/SESSION3_CONVENTIONS.md").split()
    return (added[-1] + "^") if added else None


def named_before(folder, commit):
    """True if a tracked file at the given commit names the folder."""
    if commit is None:
        return False
    done = subprocess.run(["git", "-C", str(ROOT), "grep", "-l", "-F", folder, commit, "--", "."], capture_output=True, text=True)
    return bool(done.stdout.strip())


def commit_time(commit):
    try:
        return int(git("log", "-1", "--format=%ct", commit).strip()) if commit else 0
    except (subprocess.CalledProcessError, ValueError):
        return 0


def describe(folder):
    """One line about a folder from its own README, MANIFEST or index; '' if it has none."""
    for pattern in ("README*", "readme*", "MANIFEST*", "manifest*", "INDEX*", "index*", "*/README*", "*/MANIFEST*"):
        for path in sorted(folder.glob(pattern)):
            if not path.is_file() or path.stat().st_size > 2_000_000:
                continue
            try:
                lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            except OSError:
                continue
            for line in lines:
                line = line.strip().lstrip("#").strip()
                if len(line) > 12 and not line.startswith(("{", "[", "<", "---", "===")):
                    return f"{line[:220]} ({path.relative_to(folder)})"
    return ""


def owner(path):
    """('eval', id), ('data', source), ('theory', name) or None for a tracked path."""
    parts = path.split("/")
    if parts[0] == "evals" and len(parts) >= 4 and (ROOT / "evals" / parts[1] / parts[2] / "eval.yaml").is_file():
        return "eval", parts[1] + "/" + parts[2]
    if parts[0] == "data" and len(parts) >= 3:
        return "data", parts[1]
    if parts[0] == "theories" and len(parts) >= 3:
        return "theory", parts[1]
    return None


def counted_evals():
    """{eval id: True if counted} from the scoreboard; an eval not on it is read from its eval.yaml."""
    out = {}
    try:
        board = json.loads((ROOT / "scoreboard" / "scoreboard.json").read_text(encoding="utf-8"))
        out = {entry["id"]: bool(entry.get("counts", True)) for entry in board.get("evals", [])}
    except (OSError, ValueError):
        pass
    for path in (ROOT / "evals").glob("*/*/eval.yaml"):
        eval_id = path.parent.parent.name + "/" + path.parent.name
        if eval_id not in out:
            out[eval_id] = not re.search(r"^counts:\s*false", path.read_text(encoding="utf-8", errors="replace"), re.M)
            out[eval_id] = None if not out[eval_id] else "not run"      # not on the board: no verdict on whether it counts
    return out


def survey(every=False, commit=None):
    texts = tracked_text()
    commit = commit or base_commit()
    whole = "\n".join(texts.values())
    tokens = set(re.split(r"[^A-Za-z0-9._+\-]+", whole))
    tokens |= {token.strip(".") for token in tokens}
    folders = sorted(path for path in UPLOADS.iterdir() if path.is_dir())
    names = [folder.name for folder in folders]
    # Which folders each tracked text names; and, for an eval, which it reaches through a data file it reads.
    named_in = {path: {name for name in names if name in text} for path, text in texts.items()}
    through = {}
    for path, text in texts.items():
        who = owner(path)
        if not who or who[0] != "eval":
            continue
        for source, relative in re.findall(r"data/([A-Za-z0-9._-]+)/([A-Za-z0-9._/-]+)", text):
            relative = relative.rstrip(".")
            if relative.split("/")[-1] in ("PROVENANCE.md", "README.md"):    # a pointer to the source's notes, not a data file
                continue
            reached = set(named_in.get(f"data/{source}/{relative}", set()))
            base = relative.split("/")[-1]
            for line in texts.get(f"data/{source}/PROVENANCE.md", "").splitlines():
                if base in line:
                    reached |= {name for name in names if name in line}
            through.setdefault(who[1], set()).update(reached)
    counts = counted_evals()
    rows = []
    since = commit_time(commit)
    plain = re.compile(r"[A-Za-z0-9._+\-]+\Z")
    for folder in folders:
        name = folder.name
        new = not named_before(name, commit) and folder.stat().st_mtime > since
        if not (every or new):
            continue
        used = {"eval": set(), "data": set(), "theory": set(), "other": set()}
        for path, found in named_in.items():
            if name in found:
                who = owner(path)
                used[who[0] if who else "other"].add(who[1] if who else path)
        for eval_id, reached in through.items():
            if name in reached:
                used["eval"].add(eval_id)
        files, size, unmentioned = 0, 0, []
        listing = []                                                 # paths relative to the folder
        for directory, _, basenames in os.walk(folder):
            inside = os.path.relpath(directory, folder)
            listing += [base if inside == "." else inside + "/" + base for base in basenames]
        big = len(listing) > BIG_FOLDER
        for relative in listing:
            files += 1
            try:
                size += os.path.getsize(os.path.join(folder, relative))
            except OSError:
                pass
            base = relative.rsplit("/", 1)[-1]
            if base in tokens or base.strip(".") in tokens:
                continue
            if not big and not plain.match(base) and base in whole:   # a name with spaces or brackets: look for it as written
                continue
            # A paper is often cited by its arXiv number and not by its file name (src__1011.3495.pdf, crit__gr-qc_0411113.pdf).
            numbers = re.findall(r"(?<!\d)(\d{4}\.\d{4,5})(?!\d)", base) + [f"{archive}/{number}" for archive, number in re.findall(r"([a-z]+(?:-[a-z]+)?)_(\d{7})(?!\d)", base)]
            if not big and any(number in whole for number in numbers):
                continue
            unmentioned.append(relative)
        # The parts of the folder (its subfolders, below a single wrapper directory if there is one): is each named anywhere?
        # A HEPData record is named by its number (ins552446), a paper by its file name.
        top = ""
        for _ in range(3):
            children = {relative[len(top):].split("/", 1)[0] for relative in listing if relative.startswith(top)}
            only = next(iter(children)) if len(children) == 1 else None
            if only and any(relative.startswith(top + only + "/") for relative in listing):
                top += only + "/"
            else:
                break
        missing = set(unmentioned)
        groups = {}
        for relative in listing:
            groups.setdefault(relative[len(top):].split("/", 1)[0], []).append(relative)
        parts = []
        for child in sorted(groups):
            record = re.match(r"(ins\d+)_", child)
            parts.append({"name": top + child, "files": len(groups[child]),
                          "named": (child in tokens if big else child in whole) or bool(record and record.group(1) in tokens),
                          "files_mentioned": sum(1 for relative in groups[child] if relative not in missing)})
        rows.append({"folder": name, "new": new, "files": files, "megabytes": round(size / 1e6, 1), "about": describe(folder), "parts": parts,
                     "data_sources": sorted(used["data"]),
                     "evals": [{"id": eval_id, "counts": counts.get(eval_id)} for eval_id in sorted(used["eval"])],
                     "theories": sorted(used["theory"]), "named_elsewhere": sorted(used["other"]),
                     "unmentioned": sorted(unmentioned)})
    return {"uploads": str(UPLOADS), "before": commit, "folders": rows}


def markdown(report):
    out = [f"Generated by tools/uploads_coverage.py from {report['uploads']}; a folder is new if no tracked file at {report['before']} names it "
           "and it was last changed after that commit.", "",
           "| folder | files | MB | data sources that name it | evals (counted; shown, not counted) | theory rows that name it | files nothing mentions |",
           "|---|---|---|---|---|---|---|"]
    for row in report["folders"]:
        counted = [item["id"] for item in row["evals"] if item["counts"] is True]
        shown = [item["id"] for item in row["evals"] if item["counts"] is not True]
        evals = "; ".join(filter(None, [", ".join(counted), ("shown: " + ", ".join(shown)) if shown else ""])) or "none"
        out.append(f"| {row['folder']} | {row['files']} | {row['megabytes']:.0f} | {', '.join(row['data_sources']) or 'none'} | {evals} | "
                   f"{', '.join(row['theories']) or 'none'} | {len(row['unmentioned'])} of {row['files']} |")
    out += ["", "Files whose basename appears nowhere in the tracked text of the repository, by folder "
            "(listed in full for 20 or fewer, otherwise counted by subfolder):", ""]
    for row in report["folders"]:
        missing = row["unmentioned"]
        if not missing:
            out.append(f"- {row['folder']}: every file is mentioned")
        elif len(missing) <= 20:
            out.append(f"- {row['folder']} ({len(missing)} of {row['files']}): " + "; ".join(missing))
        else:
            groups = {}
            for path in missing:
                groups[path.split("/")[0] if "/" in path else "(top level)"] = groups.get(path.split("/")[0] if "/" in path else "(top level)", 0) + 1
            parts = ", ".join(f"{key} {value}" for key, value in sorted(groups.items(), key=lambda item: -item[1])[:12])
            more = len(groups) - 12
            out.append(f"- {row['folder']} ({len(missing)} of {row['files']}): {parts}" + (f", and {more} more subfolders" if more > 0 else ""))
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    arguments = sys.argv[1:]
    before = arguments[arguments.index("--before") + 1] if "--before" in arguments else None
    result = survey(every="--all" in arguments, commit=before)
    sys.stdout.write(json.dumps(result, indent=1) + "\n" if "--json" in arguments else markdown(result))
