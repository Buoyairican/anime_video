# Editing (CapCut)

## Canvas

Use **16:9, 1920×1080, 24 fps**. If the venue screen is 4:3, tell Ayoub before the demo, because the framing changes.

## Split screen (scenes 1–6)

- The left half (960×1080) is Ayoub; the right half is Aya.
- Each clip is square. Scale it to the full height (1080) and centre it in its half; the outer edges are cropped.
- Draw a thin white divider line in the middle (4 px).
- **Ayoub's half:** many quick cuts, with whip-pan transitions between scenes.
- **Aya's half:** one take per scene, with soft dissolves between scenes. If her take is shorter than Ayoub's side, slow it to 60–80% (2D anime handles that well) and hold the last frame.

## Time overlays (the AI never draws numbers)

| Scene | Ayoub: on the blank phone screen in `ayoub-phone` | Aya: small tag near her clock or watch |
|---|---|---|
| 1 | **8:40** over the eye close-up (`ayoub-1b`), on the snap | 6:30 |
| 2 | 8:46 | 6:50 |
| 3 | 8:52 | 7:10 |
| 4 | 8:55 | 7:30 |
| 5 | 8:59 | 7:50 |
| 6 | **9:08** on the handlebar phone (`ayoub-6d`) | 8:30 (walking), 8:45 (sitting) |
| 7 | (none) | **9:15**: the moment both timelines meet |

- **Ayoub's times:** big bold numbers, red-orange (#FF5A36) with a thick black outline. Each check is a bit **bigger** than the last, with a camera shake and a hit sound.
- **Aya's times:** small white numbers in a rounded teal tag (#1F6F7A). Fade in and out over about 1–1.5 s. They stay small and calm.
- **Optional:** a sign reading "TeleNet Solutions" on the office building in `aya-6a`, added as text in CapCut.

## Scene 7 (full screen)

- Just before `final-7a`, slide the divider and the two halves away, so the hallway fills the screen.
- Play `final-7c` at **50% speed**. Hold Aya's deadpan face for half a second, because it is the punchline.
- On `final-7d`, cut to **black exactly on the click** of the handle. Hold the black for 0.5 s, then end. The jury starts live.

## Sound

- **Ayoub's side is loud.** Record Ayoub's real sounds on a phone: the gasp, "no no no", "where is it… where is it…", groans, heavy breathing. Add the sound effects: phone buzz, slap, thud, razor, splat, paper avalanche, keys, engine.
- **Aya's side is quiet:** birds, water, kettle, pages turning, soft footsteps.
- **Epic hits on the SERIOUS moments** sell the anime feel:
  - an orchestral hit when the eye snaps open (8:40);
  - a short hit on each phone check;
  - one second of heavenly choir when he finds the CV;
  - a guitar hit on the motorcycle launch.
- Every shot has its sound listed in `shots.yaml` (the `sound` lines).

## Music

- A **clock tick** runs under the whole video as the shared beat.
- **Aya:** calm lo-fi music on the tick. **Ayoub:** drums at **double speed** on the same tick. Pick both at the same tempo (for example 90 BPM) so they never clash: hers feels slow, his feels rushed.
- As the clocks move forward, the lo-fi fades out and the drums take over.
- **Scene 7:** the music cuts out. Only a heartbeat and footsteps remain, then the slow motion past Aya, then the click, then black.
- Royalty-free sources: YouTube Audio Library and Pixabay Music.

## Export and test

- Export as H.264 MP4, 1080p, 24 fps.
- **Play it on the real projector and speakers** before the competition.
- Keep copies on a USB key and on a second device.

## Automatic Scene 1 demo (optional, needs Python + ffmpeg)

```bash
pip install pyyaml
python scripts/demo.py sheet output/ayoub-1a.mp4   # frames with timestamps, to choose the cut points
# set the cut points in edit/demo_cuts.yaml
python scripts/demo.py assemble                    # writes output/demo_scene1.mp4
```

This builds the split screen, the divider, the 8:40 and 6:30 overlays and a clock-tick soundtrack, so you can judge the style quickly. The final edit is still done in CapCut.
