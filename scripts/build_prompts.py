#!/usr/bin/env python3
"""Build PROMPTS.md from shots.yaml.

    python scripts/build_prompts.py           # validate, then write PROMPTS.md
    python scripts/build_prompts.py --check   # validate only

Every image prompt is assembled in the same order:
STYLE, MODE, SHOT, CHARACTERS, COLOUR AND LIGHT, FRAME, AVOID.
Every motion prompt is: the shot's motion, the mode's motion feel, the shared motion rules.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing. Install it with:  pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SHOTS_FILE = ROOT / "shots.yaml"
OUT_FILE = ROOT / "PROMPTS.md"

# Names that must never reach a generator: they pull in existing characters, costumes and logos.
FORBIDDEN = [
    "one punch", "one-punch", "onepunch", "saitama", "genos", "naruto", "ghibli",
    "spirited away", "miyazaki", "chihiro", "no-face", "madhouse", "afternoon class",
    "seoro", "hobbs", "fast and furious", "fast & furious", "anime studio",
]
TIME_RE = re.compile(r"\b\d{1,2}[:h]\d{2}\b")
REF_RE = re.compile(r"\{([a-z_]+(?:\.[a-z_]+)?)\}")
TODO_MARK = "«TODO"

PHASES = {
    "characters": "Phase 1: character sheets",
    "demo": "Phase 2: the demo (scene 1)",
    "production": "Phase 3: production (scenes 2 to 7)",
}
REQUIRED = ["id", "phase", "scene", "title", "side", "mode", "ratio", "characters", "image"]
SIDE_NAMES = {"ayoub": "Ayoub side (left)", "aya": "Aya side (right)", "full": "Full screen", "sheet": "Model sheet"}


def flat(text) -> str:
    """Collapse whitespace so prompts are one clean paragraph."""
    return " ".join(str(text).split())


def resolve(text: str, data: dict, errors: list, where: str) -> str:
    """Replace {prop} and {character.outfit} references."""
    def sub(match):
        key = match.group(1)
        if "." in key:
            char, outfit = key.split(".", 1)
            try:
                return flat(data["characters"][char]["outfits"][outfit])
            except KeyError:
                errors.append(f"{where}: unknown reference {{{key}}}")
                return match.group(0)
        if key in data.get("props", {}):
            return flat(data["props"][key])
        errors.append(f"{where}: unknown reference {{{key}}}")
        return match.group(0)

    # Two passes: an outfit may itself contain a {prop}.
    for _ in range(2):
        text = REF_RE.sub(sub, text)
    return text


def character_block(shot: dict, data: dict) -> str:
    parts = []
    for name, outfit in shot["characters"].items():
        char = data["characters"][name]
        if outfit == "hand_only":
            # Insert shots: describing the face would make the model draw one.
            parts.append(f"{char['label']}: {flat(char['outfits'][outfit])}, no face; "
                         "same skin tone as the attached character sheet.")
            continue
        parts.append(f"{char['label']}: {flat(char['look'])}. Outfit: {flat(char['outfits'][outfit])}.")
    return " ".join(parts)


def image_prompt(shot: dict, data: dict, errors: list) -> str:
    style = data["style"]
    pieces = [
        f"STYLE: {flat(style['base'])}",
        f"MODE: {flat(style['modes'][shot['mode']])}",
        f"SHOT: {flat(shot['image'])}",
        f"CHARACTERS: {character_block(shot, data)}",
        f"COLOUR AND LIGHT: {flat(style['palettes'][shot['side']])}",
        f"FRAME: {flat(style['frames'][shot['ratio']])}",
        flat(style["avoid"]),
    ]
    return resolve(" ".join(pieces), data, errors, shot["id"])


def motion_prompt(shot: dict, data: dict, errors: list) -> str:
    motion = data["style"]["motion"]
    pieces = [flat(shot["motion"])]
    if shot["mode"] in motion:
        pieces.append(flat(motion[shot["mode"]]))
    pieces.append(flat(motion["base"]))
    return resolve(" ".join(pieces), data, errors, shot["id"])


def validate(data: dict) -> tuple[list, list]:
    errors, todo_ids = [], []
    for key in ("style", "characters", "shots"):
        if key not in data:
            errors.append(f"shots.yaml: missing top-level '{key}'")
    if errors:
        return errors, todo_ids

    style = data["style"]
    seen = set()
    for i, shot in enumerate(data["shots"]):
        where = shot.get("id", f"shot #{i + 1}")
        missing = [k for k in REQUIRED if k not in shot]
        if missing:
            errors.append(f"{where}: missing {', '.join(missing)}")
            continue
        if shot["id"] in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(shot["id"])
        if shot["phase"] not in PHASES:
            errors.append(f"{where}: phase must be one of {list(PHASES)}")
        if shot["mode"] not in style["modes"]:
            errors.append(f"{where}: unknown mode '{shot['mode']}'")
        if shot["side"] not in style["palettes"]:
            errors.append(f"{where}: unknown side '{shot['side']}'")
        if shot["ratio"] not in style["frames"]:
            errors.append(f"{where}: unknown ratio '{shot['ratio']}'")
        if shot["phase"] != "characters" and not shot.get("motion"):
            errors.append(f"{where}: missing motion prompt")
        if not isinstance(shot["characters"], dict) or not shot["characters"]:
            errors.append(f"{where}: characters must be a map like {{ayoub: pajamas}}")
            continue
        for name, outfit in shot["characters"].items():
            if name not in data["characters"]:
                errors.append(f"{where}: unknown character '{name}'")
            elif outfit not in data["characters"][name]["outfits"]:
                errors.append(f"{where}: unknown outfit '{outfit}' for {name}")
        for field in ("image", "motion"):
            if shot.get(field) and TIME_RE.search(str(shot[field])):
                errors.append(f"{where}: '{field}' contains a clock time; put times in 'overlay'")
    if errors:
        return errors, todo_ids

    for shot in data["shots"]:
        texts = [image_prompt(shot, data, errors)]
        if shot.get("motion"):
            texts.append(motion_prompt(shot, data, errors))
        joined = " ".join(texts)
        low = joined.lower()
        for name in FORBIDDEN:
            if name in low:
                errors.append(f"{shot['id']}: banned name '{name}' in a prompt")
        if TODO_MARK in joined:
            todo_ids.append(shot["id"])
    return list(dict.fromkeys(errors)), todo_ids


def render(data: dict, todo_ids: list) -> str:
    errors: list = []
    out = [
        "# PROMPTS",
        "",
        "> Built from `shots.yaml` by `scripts/build_prompts.py`. **Do not edit by hand.** "
        "Change `shots.yaml`, then rebuild.",
        "",
        "How to use: generate the still with the **image prompt** and the listed reference attached. "
        "Get an OK. Then animate that approved still (image-to-video, still = start frame) with the "
        "**motion prompt**. Times and other on-screen numbers are added in editing, never by the AI.",
        "",
    ]
    if todo_ids:
        out += [
            f"> ⚠️ **{len(todo_ids)} prompts still contain «TODO».** Ask the humans, fill "
            "`shots.yaml`, rebuild. Never send a prompt with «TODO» to Higgsfield.",
            "",
        ]
    out += ["## Contents", ""]
    for phase, label in PHASES.items():
        ids = [s["id"] for s in data["shots"] if s["phase"] == phase]
        out.append(f"- **{label}:** " + ", ".join(f"`{i}`" for i in ids))
    out.append("")

    for phase, label in PHASES.items():
        out += [f"## {label}", ""]
        for shot in (s for s in data["shots"] if s["phase"] == phase):
            mode = shot["mode"].upper()
            meta = [f"Scene {shot['scene']}" if shot["scene"] else "Characters",
                    SIDE_NAMES.get(shot["side"], shot["side"]), mode, shot["ratio"]]
            if shot.get("clip_s"):
                meta.append(f"{shot['clip_s']} s clip")
            out += [f"### `{shot['id']}`: {shot['title']}", "", " · ".join(meta), ""]
            if shot["phase"] == "characters":
                who = ", ".join(n.capitalize() for n in shot["characters"])
                out.append(f"**Attach:** real photos of {who}, uploaded through the Higgsfield upload window (with consent).")
            else:
                refs = ", ".join(f"`char-{n}`" for n in shot["characters"])
                out.append(f"**Attach:** the approved character sheet {refs}.")
            out += ["", "**Image prompt**", "", "```text", image_prompt(shot, data, errors), "```", ""]
            if shot.get("motion"):
                out += ["**Motion prompt** (start frame = the approved still)", "",
                        "```text", motion_prompt(shot, data, errors), "```", ""]
            notes = []
            for key, label_ in (("overlay", "Time overlay (editing)"), ("edit", "Edit"),
                                ("fallback", "If it fails twice"), ("note", "Note")):
                if shot.get(key):
                    notes.append(f"- **{label_}:** {flat(shot[key])}")
            if notes:
                out += notes + [""]
    if errors:
        raise SystemExit("\n".join(errors))
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="validate only, don't write PROMPTS.md")
    args = parser.parse_args()

    data = yaml.safe_load(SHOTS_FILE.read_text(encoding="utf-8"))
    errors, todo_ids = validate(data)
    if errors:
        print("shots.yaml has problems:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    n = len(data["shots"])
    if todo_ids:
        print(f"Warning: {len(todo_ids)} of {n} prompts still contain «TODO»: {', '.join(todo_ids)}")
    if args.check:
        print(f"OK: {n} shots valid.")
        return
    OUT_FILE.write_text(render(data, todo_ids), encoding="utf-8")
    print(f"Wrote {OUT_FILE.relative_to(ROOT)} ({n} shots).")


if __name__ == "__main__":
    main()
