# PROMPTS

> Built from `shots.yaml` by `scripts/build_prompts.py`. **Do not edit by hand.** Change `shots.yaml`, then rebuild.

How to use: generate the still with the **image prompt** and the listed reference attached. Get an OK. Then animate that approved still (image-to-video, still = start frame) with the **motion prompt**. Times and other on-screen numbers are added in editing, never by the AI.

> ⚠️ **29 prompts still contain «TODO».** Ask the humans, fill `shots.yaml`, rebuild. Never send a prompt with «TODO» to Higgsfield.

## Contents

- **Phase 1: character sheets:** `char-ayoub`, `char-aya`
- **Phase 2: the demo (scene 1):** `ayoub-1a`, `ayoub-1b`, `ayoub-1c`, `ayoub-1d`, `aya-1`
- **Phase 3: production (scenes 2 to 7):** `ayoub-2a`, `ayoub-2b`, `ayoub-phone`, `aya-2`, `ayoub-3a`, `ayoub-3b`, `aya-3`, `ayoub-4a`, `aya-4`, `ayoub-5a`, `ayoub-5b`, `aya-5`, `ayoub-6a`, `ayoub-6b`, `ayoub-6c`, `ayoub-6d`, `ayoub-6e`, `aya-6a`, `aya-6b`, `final-7a`, `final-7b`, `final-7c`, `final-7d`

## Phase 1: character sheets

### `char-ayoub`: Ayoub character sheet

Characters · Model sheet · SHEET · 16:9

**Attach:** real photos of Ayoub, uploaded through the Higgsfield upload window (with consent).

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: Character model sheet for an animation team: clean line art, flat colours, the same proportions in every view. SHOT: Character model sheet of AYOUB on one page: full-body front view and side view in his interview outfit; one full-body front view in his home clothes (plain grey t-shirt and dark shorts); and two head close-ups side by side: (1) his SIMPLE deadpan face, very plain with tiny dot-like eyes behind the glasses, (2) his SERIOUS face, intense and highly detailed, sharp shadows, a sweat drop. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Even, neutral light on a plain light-grey background. FRAME: Wide 16:9 cinematic frame. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

- **Note:** Attach the real photos of Ayoub (with his OK). Once approved, this sheet is the reference image for every Ayoub shot.

### `char-aya`: Aya character sheet

Characters · Model sheet · SHEET · 16:9

**Attach:** real photos of Aya, uploaded through the Higgsfield upload window (with consent).

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: Character model sheet for an animation team: clean line art, flat colours, the same proportions in every view. SHOT: Character model sheet of AYA on one page: full-body front view and side view in her interview outfit; one full-body front view in her home clothes («TODO: what Aya agrees to be shown wearing at home, e.g. soft blue pyjamas»); and two head close-ups side by side: (1) her CLEAN face, calm and confident, (2) her SIMPLE deadpan "what?" face, very plain with tiny dot-like eyes. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. COLOUR AND LIGHT: Even, neutral light on a plain light-grey background. FRAME: Wide 16:9 cinematic frame. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

- **Note:** Attach the real photos of Aya (with her OK). Once approved, this sheet is the reference image for every Aya shot.

## Phase 2: the demo (scene 1)

### `ayoub-1a`: Snooze x3

Scene 1 · Ayoub side (left) · SIMPLE · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: Side view of a small, slightly messy bedroom just before sunrise, curtains closed with a thin line of warm light. AYOUB sleeps on his stomach, mouth open, one arm hanging off the bed. His glasses lie folded on the nightstand next to a smartphone whose screen glows, blank. Static wide shot. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: plain grey t-shirt and dark shorts. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Static camera. The phone vibrates and lights up. His hand slowly lifts, slaps the phone flat and flops back down. He keeps sleeping. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Use this clip three times in a row (the three snoozes), hard cuts. No time shown yet.

### `ayoub-1b`: The eye

Scene 1 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: Extreme close-up of AYOUB's face on the pillow, without his glasses, one eye half open. The cold glow of the phone screen lights his face from below. Dramatic shadows, a sweat drop forming. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: plain grey t-shirt and dark shorts. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Slow push-in on the eye. The eye blinks heavily, then snaps wide open in shock, the pupil shrinks, radiating focus lines burst behind him. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 8:40, big, the moment the eye snaps open
- **Edit:** Camera shake and a dramatic hit on the snap.
- **If it fails twice:** Keep only the still and fake the move in the edit with a fast zoom, a shake and the hit sound.

### `ayoub-1c`: Dizzy fall

Scene 1 · Ayoub side (left) · SIMPLE · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: The camera faces the bed head-on. AYOUB stands on the mattress, half asleep, glasses crooked, phone in one hand, knees wobbly, blank deadpan face. Messy bedroom behind him. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: plain grey t-shirt and dark shorts. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Slight handheld shake. He sways dizzily left and right, then tips forward and falls off the bed, out of the bottom of the frame. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **If it fails twice:** Use only the sway, cut on the tip-over, and sell the fall with the thud and a camera shake on the next shot.

### `ayoub-1d`: Up and run

Scene 1 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: Low camera on the bedroom floor next to the bed. AYOUB lies face-down, glasses crooked, the blanket tangled around one leg, eyes fierce and determined. Speed lines starting behind him. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: plain grey t-shirt and dark shorts. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
He pushes himself up explosively and sprints straight toward the camera; strong speed lines; the camera shakes as he rushes past. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Whip pan out of this shot into scene 2.

### `aya-1`: Calm wake-up

Scene 1 · Aya side (right) · CLEAN · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A tidy, calm bedroom at dawn. AYA sits up in bed, relaxed, stretching. A small digital alarm clock with a blank display stands on the nightstand. Curtains still closed. Wide, steady shot. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: what Aya agrees to be shown wearing at home, e.g. soft blue pyjamas». COLOUR AND LIGHT: Cool palette: soft blue, teal and clean white; gentle diffused morning light; tidy and calm. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Steady camera, slow push-in. She calmly switches off the alarm, glances at the clock, stands up and opens the curtains; soft light fills the room. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 6:30, small pop-up tag when she glances at the clock
- **Edit:** One take for the whole scene. If it is shorter than Ayoub's side, slow it to 60-80% and hold the last frame.

## Phase 3: production (scenes 2 to 7)

### `ayoub-2a`: Brush, shave, sock

Scene 2 · Ayoub side (left) · SIMPLE · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: A small bathroom with a mirror and a sink. AYOUB, glasses on, a toothbrush sticking out of his mouth, an electric razor in one hand shaving his beard in messy strokes, balancing on one foot while pulling a sock onto the other. Shaving foam on one ear. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: plain grey t-shirt and dark shorts. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Handheld shake. He hops on one foot, brushing and shaving at the same time, nearly falls and catches himself on the sink. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

### `ayoub-2b`: The toothpaste drop

Scene 2 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: Dramatic close-up: a big drop of toothpaste falls from AYOUB's mouth toward his grey t-shirt, frozen in mid-air, his horrified, highly detailed face behind it, heavy shadows, focus lines. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: plain grey t-shirt and dark shorts. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Slow motion: the toothpaste drop falls and splats on his t-shirt; his eyes widen in horror; then he looks down at his phone. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Then the phone insert (ayoub-phone) with the time, then back to his face.

### `ayoub-phone`: Phone insert (reused for every clock check)

Scene 2 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: Extreme close-up of a smartphone held in AYOUB's slightly shaking hand, the screen bright and completely blank, dramatic lighting, a sweat drop on the thumb, radiating focus lines. CHARACTERS: AYOUB: only his hand and wrist are visible, no sleeve, no face; same skin tone as the attached character sheet. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Fast push-in until the blank screen fills almost the whole frame; slight shake. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** The time on the blank screen: 8:46 (scene 2), 8:52 (3), 8:55 (4), 8:59 (5). Bigger every time.
- **Edit:** Generate once, reuse in scenes 2 to 5.

### `aya-2`: Calm bathroom

Scene 2 · Aya side (right) · CLEAN · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A bright, tidy bathroom. AYA washes her face at the sink; a small digital clock with a blank display sits on the shelf. Calm, wide shot. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: what Aya agrees to be shown wearing at home, e.g. soft blue pyjamas». COLOUR AND LIGHT: Cool palette: soft blue, teal and clean white; gentle diffused morning light; tidy and calm. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Steady camera. She rinses her face, dries it with a towel, tidies her appearance in the mirror, glances at the clock and smiles at her reflection. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 6:50, small pop-up tag

### `ayoub-3a`: Shirt from the pile

Scene 3 · Ayoub side (left) · SIMPLE · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: Corner of the bedroom, a chair buried under a pile of clothes. AYOUB, glasses on, pulls a badly wrinkled white shirt out of the pile with a blank deadpan face; other clothes slide off the pile. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: plain grey t-shirt, black trousers, one red sock and one blue sock. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Handheld. He yanks the shirt out, clothes fly off the pile, he stares at the wrinkles for a beat, shrugs and pulls the shirt on fast. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

### `ayoub-3b`: The tie fight

Scene 3 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: Tight close-up of AYOUB tying his tie in front of a mirror, knot crooked, collar twisted, intense stressed face, sweat drops, dramatic shadows. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
His hands fight with the tie; he yanks the knot and pulls at it in frustration, then snaps his eyes down to his phone. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Then the phone insert with the time, then back to his more panicked face.

### `aya-3`: Blazer in one move

Scene 3 · Aya side (right) · CLEAN · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A tidy bedroom. Her ironed blazer hangs neatly on the wardrobe door. AYA, in the rest of her interview outfit, stands in front of a full-length mirror; a small digital clock with a blank display on the dresser. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. COLOUR AND LIGHT: Cool palette: soft blue, teal and clean white; gentle diffused morning light; tidy and calm. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Steady camera, slow move. She takes the blazer and slides it on in one smooth move, adjusts the collar, glances at the clock, satisfied. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 7:10, small pop-up tag

### `ayoub-4a`: Strong coffee

Scene 4 · Ayoub side (left) · SIMPLE · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: A small kitchen. AYOUB stands at the counter, a piece of bread in his mouth, holding a mug of very strong black coffee, crooked tie, wrinkled white shirt. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
He gulps the coffee, his face twists at the bitterness, steam puffs out of his mouth because it is too hot, and a splash of coffee spills onto his white shirt, leaving a brown stain. He glances at his phone. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Then the phone insert with the time. From here on the coffee stain stays on his shirt, in the video and on stage.

### `aya-4`: Tea and notes

Scene 4 · Aya side (right) · CLEAN · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A calm kitchen table by a window. AYA sits with a cup of tea and a small breakfast, reading notes on paper drawn as simple grey lines, nothing readable; a digital clock with a blank display on the wall. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. COLOUR AND LIGHT: Cool palette: soft blue, teal and clean white; gentle diffused morning light; tidy and calm. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Steady camera. She sips her tea, turns a page of her notes, glances at the clock, relaxed. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 7:30, small pop-up tag

### `ayoub-5a`: Paper avalanche

Scene 5 · Ayoub side (left) · SIMPLE · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: A desk buried under a mountain of papers. AYOUB, coffee stain on his shirt, digs into the pile with both hands, deadpan face. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Handheld. The pile slides off the desk onto the floor; he dives in, throwing pages over his shoulder; pages stick to his hands. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

### `ayoub-5b`: The legendary CV

Scene 5 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: AYOUB on his knees among scattered papers, holding up a single sheet (his CV, drawn with simple grey lines, nothing readable) with both hands toward the light like a legendary treasure: god rays, sparkles, epic low angle, tears of relief in his eyes. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
He raises the page in triumph as light beams shine; one beat of relief; then he snaps back to panic, stuffs it with a crumpled report into his backpack and checks his phone. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Then the phone insert with the time.

### `aya-5`: Neat folder, company research

Scene 5 · Aya side (right) · CLEAN · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A neat desk. AYA places copies of her CV (simple grey lines, nothing readable) into a clean folder; an open laptop shows a company web page and small profile pictures (nothing readable); a digital clock with a blank display on the desk. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. COLOUR AND LIGHT: Cool palette: soft blue, teal and clean white; gentle diffused morning light; tidy and calm. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Steady camera. She closes the folder neatly, scrolls the laptop calmly, glances at the clock and nods to herself. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 7:50, small pop-up tag

### `ayoub-6a`: No keys

Scene 6 · Ayoub side (left) · SIMPLE · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: Ground floor, in front of a closed metal roll-up garage door. AYOUB, backpack on, crooked tie, coffee stain, reaches for the door with a blank deadpan face. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
He grabs the door handle, stops, pats his trouser pockets: no keys. He freezes; his face slowly drops into deadpan horror. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

### `ayoub-6b`: Up the stairs

Scene 6 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: A narrow home staircase seen from below at a dramatic angle. AYOUB sprints up the stairs two steps at a time, intense determined face, speed lines. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Fast sprint up the stairs and out of frame; strong speed lines; camera shake. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Keep it under one second.

### `ayoub-6c`: Down with the keys

Scene 6 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: The same staircase seen from above. AYOUB sprints down holding a set of keys high like a trophy, speed lines. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked, black trousers, one red sock and one blue sock, black backpack. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Fast sprint down the stairs toward the camera, keys jangling, camera shake. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Keep it under one second.

### `ayoub-6d`: Motorcycle launch

Scene 6 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: Inside the garage, the metal roll-up garage door half open, morning light flooding in. AYOUB sits on his motorcycle («TODO: type and colour of Ayoub's motorcycle, e.g. black scooter»), putting on his helmet; a smartphone mounted on the handlebar shows a bright blank screen. Epic hero-launch framing: low angle, strong backlight. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked, black trousers, black backpack, «TODO: helmet colour, e.g. matte black» helmet. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
He snaps the helmet visor down, the engine starts with a puff of exhaust, he revs and launches out of the garage toward the camera. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 9:08 on the handlebar phone

### `ayoub-6e`: Through traffic

Scene 6 · Ayoub side (left) · SERIOUS · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: A city street in the morning, low angle near the road. AYOUB rides his motorcycle («TODO: type and colour of Ayoub's motorcycle, e.g. black scooter») fast, leaning forward, helmet on, backpack on, cars around him with no readable signs or plates, strong speed lines. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked, black trousers, black backpack, «TODO: helmet colour, e.g. matte black» helmet. COLOUR AND LIGHT: Warm palette: amber, orange and muted red accents; harsh, slightly overexposed morning light; a little messy, never chaotic. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Fast tracking shot beside him as he weaves between cars; speed lines; wind; camera shake. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

### `aya-6a`: Calm walk

Scene 6 · Aya side (right) · CLEAN · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A quiet, sunny street in the morning. AYA walks calmly along the sidewalk, earphones in, folder under her arm, toward a modern glass office building with no signs and no text. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. COLOUR AND LIGHT: Cool palette: soft blue, teal and clean white; gentle diffused morning light; tidy and calm. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Slow, steady tracking shot beside her as she walks calmly and glances at her wristwatch. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 8:30, small pop-up tag at the watch glance

### `aya-6b`: Early in the waiting area

Scene 6 · Aya side (right) · CLEAN · 1:1 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A long, bright ground-floor office hallway with glass walls, a row of waiting chairs along one side and a closed wooden meeting-room door at the far end. AYA sits down on one of the waiting chairs, places her folder on her lap and straightens her back, calm and ready. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. COLOUR AND LIGHT: Cool palette: soft blue, teal and clean white; gentle diffused morning light; tidy and calm. FRAME: Square frame. Keep the subject centred and keep the outer left and right tenth of the frame free of important details, because it will be cropped for a split screen. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Steady camera. She sits down calmly, settles the folder on her lap and glances at her watch. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 8:45, small pop-up tag

### `final-7a`: He bursts in

Scene 7 · Full screen · SERIOUS · 16:9 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: The glass entrance of a modern office building, seen from inside. AYOUB bursts through the doors and sprints toward the camera into a bright hallway, fierce face, tie flying, speed lines. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked and flying, black trousers, black backpack, holding his «TODO: helmet colour, e.g. matte black» helmet in one hand, out of breath. COLOUR AND LIGHT: Neutral office palette: clean white and light grey; warm orange accent light on the young man, cool blue accent light on the young woman. FRAME: Wide 16:9 cinematic frame. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
He bursts in and sprints toward the camera; the camera tracks backward; speed lines; shake. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** The split-screen divider slides away just before this shot. From here on, full screen.

### `final-7b`: Aya checks her watch

Scene 7 · Full screen · CLEAN · 16:9 · 5 s clip

**Attach:** the approved character sheet `char-aya`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: CLEAN drawing mode (calm and competent): balanced standard anime proportions, neat crisp line art, soft but clear shading, relaxed confident expression, steady eye-level framing, generous empty space. SHOT: A long, bright ground-floor office hallway with glass walls, a row of waiting chairs along one side and a closed wooden meeting-room door at the far end. AYA sits calmly on one of the waiting chairs, folder on her lap, looking at her wristwatch. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. COLOUR AND LIGHT: Neutral office palette: clean white and light grey; warm orange accent light on the young man, cool blue accent light on the young woman. FRAME: Wide 16:9 cinematic frame. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Static camera. She glances at her watch, then hears footsteps and slowly looks up toward the entrance. Slow, smooth, gentle motion; steady camera. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Time overlay (editing):** 9:15, small pop-up tag at the watch glance (both timelines meet here)

### `final-7c`: The deadpan pass

Scene 7 · Full screen · SIMPLE · 16:9 · 5 s clip

**Attach:** the approved character sheet `char-aya`, `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SIMPLE drawing mode (deadpan comedy): the character is drawn deliberately plain and low-detail: simple rounded shapes, tiny dot-like eyes, small flat mouth, almost no shading, blank unbothered expression, flat static framing. The joke is how plain it looks. SHOT: A long, bright ground-floor office hallway with glass walls, a row of waiting chairs along one side and a closed wooden meeting-room door at the far end. Medium shot of AYA on her waiting chair, her face in SIMPLE mode: tiny dot eyes, a flat deadpan "what?" expression, while AYOUB rushes past in the foreground as a motion-blurred streak. CHARACTERS: AYA: young woman in her early 20s, «TODO: hair or headscarf, colour and style», «TODO: glasses or not», «TODO: skin tone», calm upright posture. Outfit: «TODO: her real stage outfit, e.g. navy blazer, white top, dark trousers», carrying a neat folder. AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked and flying, black trousers, black backpack, holding his «TODO: helmet colour, e.g. matte black» helmet in one hand, out of breath. COLOUR AND LIGHT: Neutral office palette: clean white and light grey; warm orange accent light on the young man, cool blue accent light on the young woman. FRAME: Wide 16:9 cinematic frame. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
Slow motion: the blurred runner passes in front of her; her head turns slowly to follow him, deadpan; a gust of wind moves her clothes. Deadpan, minimal movement, a small comedic pause before the action. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** Play at 50% speed. Her deadpan face is the punchline; hold it half a second.
- **If it fails twice:** Generate her head-turn alone (no runner) and add a motion-blur streak in the edit.

### `final-7d`: The handle

Scene 7 · Full screen · SERIOUS · 16:9 · 5 s clip

**Attach:** the approved character sheet `char-ayoub`.

**Image prompt**

```text
STYLE: Japanese TV anime, action-comedy series look, hand-drawn 2D: crisp clean black line art, bold cel shading with hard-edged two-tone shadows, flat saturated colours, simple painted backgrounds, strong contrast, cinematic dynamic framing. MODE: SERIOUS drawing mode (mock-epic): the same character drawn with intense, over-the-top detail as if this were the climax of a battle: sharp angular features, highly detailed eyes with strong highlights, heavy black shadows and cross-hatching, dramatic rim light, sweat drops, speed lines or radiating focus lines behind, low or tilted camera angle. The joke is treating an ordinary morning like a life-or-death fight. SHOT: Extreme close-up of AYOUB's hand grabbing the handle of a closed wooden meeting-room door, wrinkled shirt cuff, dramatic side light, focus lines. CHARACTERS: AYOUB: young man in his early 20s, slim, «TODO: hair style and colour», short dark beard, round tortoiseshell glasses (always wearing them unless the shot says otherwise), «TODO: skin tone». Outfit: badly wrinkled white long-sleeve shirt with a brown coffee stain on the front, dark navy tie knotted crooked and flying, black trousers, black backpack, holding his «TODO: helmet colour, e.g. matte black» helmet in one hand, out of breath. COLOUR AND LIGHT: Neutral office palette: clean white and light grey; warm orange accent light on the young man, cool blue accent light on the young woman. FRAME: Wide 16:9 cinematic frame. Avoid: any text, letters, numbers or logos (phone screens and clock displays stay blank), speech bubbles, watermarks, superhero costumes, capes, 3D render look, photorealism, chibi proportions, extra fingers, extra people unless described.
```

**Motion prompt** (start frame = the approved still)

```text
The hand grabs the handle and starts to press it down. Stop there. Explosive fast motion, speed lines, a sharp impact on the key moment. Keep the exact art style, character design, outfit and colours of the start image. Hand-drawn 2D anime motion with snappy timing; no morphing, no 3D camera drift, no text appearing.
```

- **Edit:** HARD CUT TO BLACK on the click. Then the jury starts live on stage.
