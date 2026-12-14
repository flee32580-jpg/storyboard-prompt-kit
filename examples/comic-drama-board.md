# Storyboard prompt pack: A night-market watch repairman fixes a stranger's broken watch, and it starts ticking backwards

- Total: 60s
- Max shot length: 10s
- Style: cinematic comic-drama, warm neon night market
- Aspect ratio: 9:16
- Target tool: generic
- Genre template: suspense
- Character lock: man in his late 40s, short gray-streaked hair, clean-shaven, round glasses
- Wardrobe lock: dark green work apron over a dark red shirt
- Scene lock: crowded night-market repair stall, hanging warm bulbs, glass counter with old watches
- Prop lock: one cracked brass pocket watch, not a wristwatch
- Character reference image: reference/repairman-character.png
- Scene reference image: reference/night-market-stall.png

## ⚠️ Warnings (fix before generating)

- Reference image path does not exist locally: reference/repairman-character.png (fine if it lives on the customer's side, check the path).
- Dialogue given for 4 of 6 shots; remaining shots are silent.

## Required workflow (reference-image locking)

1. Generate the character reference image first (prompt below); pick one face/hairstyle/outfit and never swap it mid-episode. (reference already specified: reference/repairman-character.png)
2. Generate the scene reference image (same place, same light).
3. Attach the character reference image to EVERY shot (scene reference too, if supported); paste the shot Prompt verbatim and keep director notes out.
4. Generate one shot at a time and frame-check it (first/middle/last frame): face, wardrobe, prop, scene, hands, gibberish text.
5. If a shot drifts, stop there and re-roll that shot from the reference; never chain the next shot from a drifted clip.
6. Edit only after every shot passes; add subtitles in post instead of burning them in.
7. Motion details (e.g. ticking backwards) and audio cannot be verified from stills; a human must watch the final cut.

## Character reference prompt (generate this image first)

```text
Character reference sheet, single person, front-facing three-quarter portrait, man in his late 40s, short gray-streaked hair, clean-shaven, round glasses, wearing dark green work apron over a dark red shirt. Neutral expression, looking at camera, plain uncluttered background, warm practical night lighting from bulbs and lanterns, deep shadows, cinematic comic-drama, warm neon night market, sharp facial detail, 9:16 vertical composition. This exact face, hairstyle and outfit must stay identical in every later shot. No text, no watermark, no other people.
```

## Scene reference prompt

```text
Scene reference image, empty location plate with no people, crowded night-market repair stall, hanging warm bulbs, glass counter with old watches, with one cracked brass pocket watch, not a wristwatch placed naturally in frame. warm practical night lighting from bulbs and lanterns, deep shadows, cinematic comic-drama, warm neon night market, 9:16 vertical composition, clear geography that later shots can match. No readable text, no signage lettering, no watermark.
```

## Tool guidance (generic, not individually tested)

- Attach the character reference image to every shot, not just the first.
- Paste the generation prompt as-is; keep director notes out of the prompt box.
- If the tool accepts a negative prompt field, use the Negative line there; otherwise append it as a final sentence.
- Generate one shot, frame-check it, and only then move to the next shot.

## Shot 1 · Hook · 10s

**Direction (do not paste into the generator):** Open on the strongest visual moment. No slow establishing shot.

**Generation instruction:** Attach character reference image reference/repairman-character.png, paste the Prompt below verbatim, then frame-check; re-roll from the reference if it drifts. Also attach scene reference image reference/night-market-stall.png.

**Prompt:** A stranger's hand places a cracked pocket watch on the glass counter; the repairman looks up. Camera: medium close-up, eye-level, slow push-in. Style: cinematic comic-drama, warm neon night market, warm practical night lighting from bulbs and lanterns, deep shadows. Format: 9:16, 10 seconds, one continuous shot, no cuts. Same character in every shot: man in his late 40s, short gray-streaked hair, clean-shaven, round glasses. Same wardrobe in every shot: dark green work apron over a dark red shirt. Same location in every shot: crowded night-market repair stall, hanging warm bulbs, glass counter with old watches. Same prop in every shot: one cracked brass pocket watch, not a wristwatch.

**Negative:** no readable text, no signage lettering, no subtitles burned into the image, no watermark, no logo, no extra fingers, no missing fingers, no deformed hands, no face morphing, no age change, no facial hair change, no wardrobe change, no clothing colour change, no prop transformation, no duplicate character, no jump cut inside the shot, no camera teleport

- First frame: Opening composition: medium close-up, eye-level, slow push-in; action at its starting state — A stranger's hand places a cracked pocket watch on the glass counter; the repairman looks up
- Last frame: End state held for a beat, character/wardrobe/prop positions clearly readable, usable as the next shot's first-frame reference

**Continuity check:**
- Same face as the reference image: age, hair, facial hair, glasses unchanged
- Wardrobe style and colour unchanged
- Prop is the same object in the same hand
- Scene geography and lighting unchanged
- Hands normal, no gibberish text

## Shot 2 · Setup · 10s

**Direction (do not paste into the generator):** Show the character, the place, and what is at stake.

**Generation instruction:** Attach character reference image reference/repairman-character.png, paste the Prompt below verbatim, then frame-check; re-roll from the reference if it drifts. Also attach scene reference image reference/night-market-stall.png.

**Prompt:** He opens the watch case with tweezers; every gear inside is perfectly still. Camera: slow lateral tracking shot revealing the location. Style: cinematic comic-drama, warm neon night market, warm practical night lighting from bulbs and lanterns, deep shadows. Format: 9:16, 10 seconds, one continuous shot, no cuts. Same character in every shot: man in his late 40s, short gray-streaked hair, clean-shaven, round glasses. Same wardrobe in every shot: dark green work apron over a dark red shirt. Same location in every shot: crowded night-market repair stall, hanging warm bulbs, glass counter with old watches. Same prop in every shot: one cracked brass pocket watch, not a wristwatch.

**Negative:** no readable text, no signage lettering, no subtitles burned into the image, no watermark, no logo, no extra fingers, no missing fingers, no deformed hands, no face morphing, no age change, no facial hair change, no wardrobe change, no clothing colour change, no prop transformation, no duplicate character, no jump cut inside the shot, no camera teleport

- First frame: Opening composition: slow lateral tracking shot revealing the location; action at its starting state — He opens the watch case with tweezers; every gear inside is perfectly still
- Last frame: End state held for a beat, character/wardrobe/prop positions clearly readable, usable as the next shot's first-frame reference

**Continuity check:**
- Same face as the reference image: age, hair, facial hair, glasses unchanged
- Wardrobe style and colour unchanged
- Prop is the same object in the same hand
- Scene geography and lighting unchanged
- Hands normal, no gibberish text

## Shot 3 · Turn · 10s

**Direction (do not paste into the generator):** Something changes: a discovery, a decision, or a complication.

**Generation instruction:** Attach character reference image reference/repairman-character.png, paste the Prompt below verbatim, then frame-check; re-roll from the reference if it drifts. Also attach scene reference image reference/night-market-stall.png.

**Prompt:** He replaces one tiny gear and winds the crown; the second hand twitches. Camera: over-the-shoulder shot following the action. Style: cinematic comic-drama, warm neon night market, warm practical night lighting from bulbs and lanterns, deep shadows. Format: 9:16, 10 seconds, one continuous shot, no cuts. Same character in every shot: man in his late 40s, short gray-streaked hair, clean-shaven, round glasses. Same wardrobe in every shot: dark green work apron over a dark red shirt. Same location in every shot: crowded night-market repair stall, hanging warm bulbs, glass counter with old watches. Same prop in every shot: one cracked brass pocket watch, not a wristwatch.

**Negative:** no readable text, no signage lettering, no subtitles burned into the image, no watermark, no logo, no extra fingers, no missing fingers, no deformed hands, no face morphing, no age change, no facial hair change, no wardrobe change, no clothing colour change, no prop transformation, no duplicate character, no jump cut inside the shot, no camera teleport

- First frame: Opening composition: over-the-shoulder shot following the action; action at its starting state — He replaces one tiny gear and winds the crown; the second hand twitches
- Last frame: End state held for a beat, character/wardrobe/prop positions clearly readable, usable as the next shot's first-frame reference

**Continuity check:**
- Same face as the reference image: age, hair, facial hair, glasses unchanged
- Wardrobe style and colour unchanged
- Prop is the same object in the same hand
- Scene geography and lighting unchanged
- Hands normal, no gibberish text

## Shot 4 · Build · 10s

**Direction (do not paste into the generator):** Raise the tension with one clear action, not three.

**Generation instruction:** Attach character reference image reference/repairman-character.png, paste the Prompt below verbatim, then frame-check; re-roll from the reference if it drifts. Also attach scene reference image reference/night-market-stall.png.

**Prompt:** The watch starts ticking backwards; he freezes and stares at it. Camera: tracking shot moving with the character, steady pace. Style: cinematic comic-drama, warm neon night market, warm practical night lighting from bulbs and lanterns, deep shadows. Format: 9:16, 10 seconds, one continuous shot, no cuts. Same character in every shot: man in his late 40s, short gray-streaked hair, clean-shaven, round glasses. Same wardrobe in every shot: dark green work apron over a dark red shirt. Same location in every shot: crowded night-market repair stall, hanging warm bulbs, glass counter with old watches. Same prop in every shot: one cracked brass pocket watch, not a wristwatch. The character says: "这表……在倒着走。" with natural lip movement, no subtitles burned into the image.

**Negative:** no readable text, no signage lettering, no subtitles burned into the image, no watermark, no logo, no extra fingers, no missing fingers, no deformed hands, no face morphing, no age change, no facial hair change, no wardrobe change, no clothing colour change, no prop transformation, no duplicate character, no jump cut inside the shot, no camera teleport

**Dialogue:** 这表……在倒着走。

**Subtitle (add in post, do not burn in):** 这表……在倒着走。

- First frame: Opening composition: tracking shot moving with the character, steady pace; action at its starting state — The watch starts ticking backwards; he freezes and stares at it
- Last frame: End state held for a beat, character/wardrobe/prop positions clearly readable, usable as the next shot's first-frame reference

**Continuity check:**
- Same face as the reference image: age, hair, facial hair, glasses unchanged
- Wardrobe style and colour unchanged
- Prop is the same object in the same hand
- Scene geography and lighting unchanged
- Hands normal, no gibberish text

## Shot 5 · Climax · 10s

**Direction (do not paste into the generator):** The decisive action. Everything the story promised happens here.

**Generation instruction:** Attach character reference image reference/repairman-character.png, paste the Prompt below verbatim, then frame-check; re-roll from the reference if it drifts. Also attach scene reference image reference/night-market-stall.png.

**Prompt:** He looks up to return it, but the stranger is gone; only a folded note remains. Camera: close-up, eye-level, hold on the decisive action without cutting. Style: cinematic comic-drama, warm neon night market, warm practical night lighting from bulbs and lanterns, deep shadows. Format: 9:16, 10 seconds, one continuous shot, no cuts. Same character in every shot: man in his late 40s, short gray-streaked hair, clean-shaven, round glasses. Same wardrobe in every shot: dark green work apron over a dark red shirt. Same location in every shot: crowded night-market repair stall, hanging warm bulbs, glass counter with old watches. Same prop in every shot: one cracked brass pocket watch, not a wristwatch.

**Negative:** no readable text, no signage lettering, no subtitles burned into the image, no watermark, no logo, no extra fingers, no missing fingers, no deformed hands, no face morphing, no age change, no facial hair change, no wardrobe change, no clothing colour change, no prop transformation, no duplicate character, no jump cut inside the shot, no camera teleport

- First frame: Opening composition: close-up, eye-level, hold on the decisive action without cutting; action at its starting state — He looks up to return it, but the stranger is gone; only a folded note remains
- Last frame: End state held for a beat, character/wardrobe/prop positions clearly readable, usable as the next shot's first-frame reference

**Continuity check:**
- Same face as the reference image: age, hair, facial hair, glasses unchanged
- Wardrobe style and colour unchanged
- Prop is the same object in the same hand
- Scene geography and lighting unchanged
- Hands normal, no gibberish text

## Shot 6 · Payoff · 10s

**Direction (do not paste into the generator):** Land the result and hold the final frame a beat longer.

**Generation instruction:** Attach character reference image reference/repairman-character.png, paste the Prompt below verbatim, then frame-check; re-roll from the reference if it drifts. Also attach scene reference image reference/night-market-stall.png.

**Prompt:** He unfolds the note, smiles faintly, and puts the backwards watch in his own pocket. Camera: slow pull-back to a wide shot, settling into stillness. Style: cinematic comic-drama, warm neon night market, warm practical night lighting from bulbs and lanterns, deep shadows. Format: 9:16, 10 seconds, one continuous shot, no cuts. Same character in every shot: man in his late 40s, short gray-streaked hair, clean-shaven, round glasses. Same wardrobe in every shot: dark green work apron over a dark red shirt. Same location in every shot: crowded night-market repair stall, hanging warm bulbs, glass counter with old watches. Same prop in every shot: one cracked brass pocket watch, not a wristwatch.

**Negative:** no readable text, no signage lettering, no subtitles burned into the image, no watermark, no logo, no extra fingers, no missing fingers, no deformed hands, no face morphing, no age change, no facial hair change, no wardrobe change, no clothing colour change, no prop transformation, no duplicate character, no jump cut inside the shot, no camera teleport

- First frame: Opening composition: slow pull-back to a wide shot, settling into stillness; action at its starting state — He unfolds the note, smiles faintly, and puts the backwards watch in his own pocket
- Last frame: End state held for a beat, character/wardrobe/prop positions clearly readable, usable as the next shot's first-frame reference

**Continuity check:**
- Same face as the reference image: age, hair, facial hair, glasses unchanged
- Wardrobe style and colour unchanged
- Prop is the same object in the same hand
- Scene geography and lighting unchanged
- Hands normal, no gibberish text

## Per-shot QA checklist (score each 0-2)

- [ ] Shot 1: same person as the reference (age/facial hair/glasses unchanged) __ /2
- [ ] Shot 2: same person as the reference (age/facial hair/glasses unchanged) __ /2
- [ ] Shot 3: same person as the reference (age/facial hair/glasses unchanged) __ /2
- [ ] Shot 4: same person as the reference (age/facial hair/glasses unchanged) __ /2
- [ ] Shot 5: same person as the reference (age/facial hair/glasses unchanged) __ /2
- [ ] Shot 6: same person as the reference (age/facial hair/glasses unchanged) __ /2
- [ ] Wardrobe style and colour match the wardrobe lock in every shot __ /2
- [ ] Prop is the same object, same hand, no transformation __ /2
- [ ] Scene geography and lighting stay consistent __ /2
- [ ] The action actually happens; end state matches the last-frame note __ /2
- [ ] Hands are normal: no extra/missing fingers, no deformation __ /2
- [ ] No gibberish text, no watermark, no burned-in subtitles __ /2
- [ ] Verdict: any 0 = re-roll that shot from the reference; below 70% of max = re-roll the shot; never chain on from a failed shot

> Honesty note: text-only locks were tested on 2026-12-14 and did not hold a face; one retest with a character reference image did. One success does not prove every tool or genre will hold. Frame-check every shot; re-roll drifted shots from the reference instead of chaining on.
