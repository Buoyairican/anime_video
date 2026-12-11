#!/usr/bin/env python3
"""Scene 1 demo helpers. Needs Python 3.8+, PyYAML (pip install pyyaml) and ffmpeg + ffprobe on PATH.

    python scripts/demo.py sheet output/ayoub-1a.mp4    # contact sheet: one frame every 0.5 s, with timestamps
    python scripts/demo.py assemble                     # split-screen demo from edit/demo_cuts.yaml

The assembled demo is 1920x1080: Ayoub's cuts on the left half, Aya's single take on the right
half (slowed down to fit, then holding its last frame), a thin divider, the time overlays from the
cut list, and a clock tick as a temporary soundtrack.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing. Install it with:  pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
W, H = 1920, 1080
HALF = W // 2

FONT_CANDIDATES = [
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/segoeuib.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def need(tool: str) -> None:
    if not shutil.which(tool):
        sys.exit(f"'{tool}' was not found. Install ffmpeg (it includes ffprobe) and make sure it is on PATH.")


def find_font(explicit: str | None) -> str | None:
    if explicit:
        if Path(explicit).is_file():
            return explicit
        sys.exit(f"Font not found: {explicit}")
    for cand in FONT_CANDIDATES:
        if Path(cand).is_file():
            return cand
    if shutil.which("fc-match"):
        out = subprocess.run(["fc-match", "-f", "%{file}", "sans:bold"], capture_output=True, text=True)
        if out.returncode == 0 and Path(out.stdout.strip()).is_file():
            return out.stdout.strip()
    return None


def fq(path: str | Path) -> str:
    """Quote a file path for use inside an ffmpeg filter option (handles C:/ on Windows)."""
    p = Path(path).resolve().as_posix().replace("'", r"'\''")
    return "'" + p.replace(":", r"\:") + "'"


def duration(clip: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(clip)],
        capture_output=True, text=True,
    )
    if out.returncode != 0:
        sys.exit(f"Could not read {clip}: {out.stderr.strip()}")
    return float(json.loads(out.stdout)["format"]["duration"])


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit("ffmpeg failed:\n" + proc.stderr[-3000:])


def write_text(tmp: Path, name: str, text: str) -> Path:
    path = tmp / name
    path.write_text(text, encoding="utf-8")
    return path


def fit(width: int, height: int) -> str:
    """Scale to cover width x height, then centre-crop."""
    return (f"scale={width}:{height}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height},setsar=1")


# ----------------------------------------------------------------- contact sheet

def cmd_sheet(args) -> None:
    need("ffmpeg"); need("ffprobe")
    clip = Path(args.clip)
    if not clip.is_file():
        sys.exit(f"No such clip: {clip}")
    every = args.every
    frames = max(1, math.ceil(duration(clip) / every))
    cols = 5
    rows = math.ceil(frames / cols)
    out = Path(args.out) if args.out else clip.with_name(clip.stem + "_sheet.png")
    font = find_font(args.font)
    with tempfile.TemporaryDirectory() as tmpdir:
        chain = [f"fps=1/{every}", "scale=384:-2"]
        if font:
            label = write_text(Path(tmpdir), "label.txt", "%{pts:hms}")
            chain.append(f"drawtext=fontfile={fq(font)}:textfile={fq(label)}:x=8:y=8:fontsize=22:"
                         "fontcolor=white:box=1:boxcolor=black@0.65:boxborderw=6")
        chain.append(f"tile={cols}x{rows}:padding=6:margin=6")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(clip), "-vf", ",".join(chain),
             "-frames:v", "1", "-update", "1", str(out)])
    print(f"Wrote {out}  ({frames} frames, one every {every} s, read left to right)")


# ----------------------------------------------------------------- assemble

def cmd_assemble(args) -> None:
    need("ffmpeg"); need("ffprobe")
    cuts_path = Path(args.cuts)
    cfg = yaml.safe_load(cuts_path.read_text(encoding="utf-8"))
    base = ROOT
    fps = int(cfg.get("fps", 24))
    min_speed = float(cfg.get("min_speed_right", 0.6))
    out = Path(args.out or cfg.get("out", "output/demo_scene1.mp4"))
    if not out.is_absolute():
        out = base / out

    left = cfg["left"]
    right = cfg["right"]
    missing = sorted({str(seg["clip"]) for seg in left + [right] if not (base / seg["clip"]).is_file()})
    if missing:
        sys.exit("Missing clips (save the approved clips with these names):\n  " + "\n  ".join(missing))

    font = find_font(args.font)
    if not font:
        print("Warning: no bold font found, the time overlays are skipped (use --font PATH).")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        inputs: list[str] = []
        graph: list[str] = []
        total = 0.0

        for i, seg in enumerate(left):
            clip = base / seg["clip"]
            start = float(seg.get("start", 0.0))
            end = min(float(seg.get("end", duration(clip))), duration(clip))
            if end <= start:
                sys.exit(f"Bad cut for {seg['clip']}: end ({end}) must be after start ({start}).")
            seg_len = end - start
            total += seg_len
            inputs += ["-ss", f"{start:.3f}", "-t", f"{seg_len:.3f}", "-i", str(clip)]
            chain = f"[{i}:v]{fit(HALF, H)},fps={fps},format=yuv420p,setpts=PTS-STARTPTS"
            if font and seg.get("text"):
                txt = write_text(tmp, f"left{i}.txt", str(seg["text"]))
                at = float(seg.get("text_at", 0.0))
                chain += (f",drawtext=fontfile={fq(font)}:textfile={fq(txt)}:fontsize={int(H * 0.16)}:"
                          "fontcolor=0xFF5A36:borderw=10:bordercolor=black:"
                          f"x=(w-text_w)/2:y=h*0.08:enable='gte(t,{at:.3f})'")
            graph.append(chain + f"[l{i}]")
        n = len(left)
        graph.append("".join(f"[l{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[left]")

        # Right side: one take, slowed to fit (not below min_speed), then hold the last frame.
        rclip = base / right["clip"]
        rstart = float(right.get("start", 0.0))
        avail = duration(rclip) - rstart
        speed = 1.0 if avail >= total else max(avail / total, min_speed)
        ri = n
        inputs += ["-ss", f"{rstart:.3f}", "-i", str(rclip)]
        chain = (f"[{ri}:v]{fit(HALF, H)},setpts=PTS-STARTPTS,setpts={1 / speed:.4f}*PTS,fps={fps},"
                 f"format=yuv420p,tpad=stop_mode=clone:stop_duration={total:.3f},"
                 f"trim=duration={total:.3f},setpts=PTS-STARTPTS")
        if font and right.get("text"):
            txt = write_text(tmp, "right.txt", f" {right['text']} ")
            a = float(right.get("text_at", 1.0))
            b = a + float(right.get("text_for", 1.5))
            alpha = (f"if(lt(t,{a}),0,if(lt(t,{a + 0.25}),(t-{a})/0.25,"
                     f"if(lt(t,{b - 0.25}),1,if(lt(t,{b}),({b}-t)/0.25,0))))")
            chain += (f",drawtext=fontfile={fq(font)}:textfile={fq(txt)}:fontsize={int(H * 0.055)}:"
                      "fontcolor=white:box=1:boxcolor=0x1F6F7A@0.9:boxborderw=14:"
                      f"x=w-text_w-60:y=h*0.10:alpha='{alpha}'")
        graph.append(chain + "[right]")
        graph.append(f"[left][right]hstack=inputs=2,drawbox=x={HALF - 2}:y=0:w=4:h={H}:color=white:t=fill[v]")

        cmd = ["ffmpeg", "-y", "-v", "error", *inputs]
        maps = ["-map", "[v]"]
        if args.no_tick:
            maps.append("-an")
        else:
            # A soft clock tick every half second, the shared beat of the final soundtrack.
            cmd += ["-f", "lavfi", "-t", f"{total:.3f}", "-i",
                    "aevalsrc='0.35*sin(2*PI*1900*t)*exp(-70*mod(t,0.5))':s=48000:c=mono"]
            maps += ["-map", f"{n + 1}:a", "-c:a", "aac", "-b:a", "128k"]
        out.parent.mkdir(parents=True, exist_ok=True)
        cmd += ["-filter_complex", ";".join(graph), *maps,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                "-r", str(fps), "-t", f"{total:.3f}", "-movflags", "+faststart", str(out)]
        run(cmd)

    print(f"Wrote {out}  ({total:.1f} s; Aya's take at {speed:.2f}x speed"
          f"{', then holding its last frame' if avail / speed < total else ''})")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_sheet = sub.add_parser("sheet", help="contact sheet of a clip, to choose cut points")
    p_sheet.add_argument("clip")
    p_sheet.add_argument("--every", type=float, default=0.5, help="seconds between frames (default 0.5)")
    p_sheet.add_argument("--out", help="output PNG (default: next to the clip)")
    p_sheet.add_argument("--font", help="path to a .ttf/.otf font for the timestamps")
    p_sheet.set_defaults(func=cmd_sheet)

    p_asm = sub.add_parser("assemble", help="build the split-screen Scene 1 demo")
    p_asm.add_argument("--cuts", default=str(ROOT / "edit" / "demo_cuts.yaml"), help="cut list (YAML)")
    p_asm.add_argument("--out", help="output MP4 (default: from the cut list)")
    p_asm.add_argument("--font", help="path to a bold .ttf/.otf font for the time overlays")
    p_asm.add_argument("--no-tick", action="store_true", help="no clock-tick soundtrack")
    p_asm.set_defaults(func=cmd_assemble)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
