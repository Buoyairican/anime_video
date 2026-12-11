# The Perfect Candidate: opening video pipeline

This repo is a production pipeline for the 60–75 second animated split-screen opening of our play *The Perfect Candidate*. Claude and Higgsfield generate the shots, a person approves every step, and the clips are assembled in CapCut.

The style is a Japanese action-comedy anime that draws an ordinary morning like the final battle. Ayoub rushes on the left; Aya stays calm on the right. The full vision is in [story.md](story.md).

---

## For Ayoub's friend (the operator)

### 1. Connect Claude to Higgsfield (needs a paid Higgsfield plan or the 72-hour trial)

- **Claude app (web or desktop):** go to *Settings → Connectors → Add custom connector*. Name it `Higgsfield`, use the URL `https://mcp.higgsfield.ai/mcp`, click *Connect* and sign in to Higgsfield. In each chat, check that the Higgsfield connector is turned on.
- **On the 72-hour unlimited trial, use claude.ai in a browser.** The unlimited mode is reported not to work in the desktop app, in Claude Code or on higgsfield.ai.
- **Claude Code:** run these three commands:
  ```bash
  npm i -g @higgsfield/cli
  higgsfield auth login
  npx skills add higgsfield-ai/skills
  ```

### 2. Give Claude this repo

- **Claude app:**
  1. Create a Project.
  2. In the project knowledge, click **+ → GitHub**, paste this repo's URL and select all the files. If you can't see the repo, ask Ayoub to make it public or add you as a collaborator, or use *Code → Download ZIP* on GitHub and upload the files.
  3. In the Project instructions, write: `For everything about the opening video, follow CLAUDE.md in the project files.`
  4. When Ayoub updates the repo, click **Sync now**.
- **Claude Code:**
  ```bash
  git clone https://github.com/Buoyairican/anime_video
  cd anime_video
  claude
  ```
  Claude reads `CLAUDE.md` by itself.

### 3. Start

Say: **"Start the opening video pipeline."** Claude will then:

1. Check Higgsfield and ask for what it needs: budget, photos, missing details.
2. Make the two character sheets, for you to approve.
3. Make the **demo**: Scene 1 only, about 10 seconds of split screen. You and Ayoub watch it and decide **GO or NO-GO**.
4. After a GO, make the rest of the video scene by scene, always the image first, then your OK, then the video.
5. Give you the clips and the editing guide ([edit.md](edit.md)).

On the trial, say **"Start the opening video pipeline in trial mode."** instead: Claude then follows the 72-hour plan in [CLAUDE.md](CLAUDE.md).

On a paid plan, Claude tells you the credit cost and waits for your OK before every generation. When something would make the result better (a clearer photo, a real reference), Claude will say so. Answer it, because it makes a real difference.

## Have these ready

- **Photos, with each person's OK.** Ayoub: front, 3/4 and side, glasses on, daylight. Aya: front and 3/4.
- **The real stage costumes:** colours of Ayoub's shirt, tie and trousers, and Aya's outfit. The animated outfits must match what they wear on stage.
- **How Aya wants to be shown at home** in scenes 1–2. This is her choice.
- **Ayoub's motorcycle** (type and colour) and his **helmet colour**.
- **The venue screen shape:** 16:9 or 4:3.
- **A credit budget.**

## Cost

- **On Higgsfield's 72-hour unlimited trial,** generations are free. Follow "Trial mode" in [CLAUDE.md](CLAUDE.md), and **cancel the auto-renewal right after activating**: it must be done at least 24 hours before the end, or the trial becomes a paid Ultra plan.
- **On a paid plan,** the price depends mostly on the video model. A November 2026 check listed about 7.5 credits per generation for Kling 3.0, 35 for Seedance 2.5 and 40 for Veo 3.1. Images cost a fraction of a credit. With 28 clips plus retries, that's roughly 300 credits on Kling, or 1,000–1,500 on Seedance. Ask Claude for the real price before choosing.

## Privacy

Photos and generated media never go to GitHub: `references/` and `output/` are git-ignored. In the Claude app, upload photos straight into the Higgsfield upload window when Claude asks. In Claude Code, keep them in `references/` on your machine.

## Files

| File | What it is |
|---|---|
| [CLAUDE.md](CLAUDE.md) | The rules and steps Claude follows |
| [story.md](story.md) | The vision, scene by scene, and the link to the live stage |
| [shots.yaml](shots.yaml) | Single source of truth: style, characters, props, every shot |
| [PROMPTS.md](PROMPTS.md) | Finished prompts built from `shots.yaml` (don't edit by hand) |
| [edit.md](edit.md) | Editing in CapCut: split screen, time overlays, sound, music |
| [progress.md](progress.md) | Status of every shot |
| [edit/demo_cuts.yaml](edit/demo_cuts.yaml) | Cut list for the automatic Scene 1 demo |
| [scripts/build_prompts.py](scripts/build_prompts.py) | Rebuilds `PROMPTS.md` (`pip install pyyaml`) |
| [scripts/demo.py](scripts/demo.py) | Contact sheets and automatic demo assembly (needs ffmpeg) |

## For Ayoub (director)

To change the look or a shot, edit `shots.yaml`, run `python scripts/build_prompts.py`, then commit and push. Lock the style after the demo GO.
