# First-shot playbook

Read this before the first draft, and run the gate before anybody sees it. Each line was once a correction on a finished draft. Doing them on draft one is the point.

## Story
- Ask first: what looks best for this video? The best footage wins each slot (V96).
- A vlog has the creator's voice as its spine: a hook with the question, who and what is at stake, scenes joined by one-line bridges, an ending (V85).
- Keep real time order unless the story needs otherwise.
- An example from the creator is a sample. List all footage of that kind (V44).
- Know who is on screen before you name them (V45).
- Do not explain what viewers know (V90). Cut the lines that only describe the picture (V94).
- Funny before the big moment, sincere after it (V81).

## Voice
- The real voice only (V01). Relaxed energy, about 6 out of 10. Fans off, mic below the mouth.
- Measure the take, then fix it. No isolator on anything people will hear (V02).
- Keep compression light. In a scene with live sound, the voice sits about 3 dB under it. Music and scene sound start to dip 0.3 s before the voice.
- Cut fillers, repeats and failed takes (V06).

## Captions
- Every spoken line has one (V13). Four to seven words, ten at most (V93).
- Yellow, soft shadow, about 60% of height (V12, V50).
- In a music video: small, white, lower left (V91).

## Edit
- Let lines finish and moments land. Fast cuts only for action (V89).
- One deliberate silent or black beat per video at most (V89).
- Original camera sound for dialogue. A low music bed under other parts.
- Combat footage gets no music. The crowd, the corner and the hits carry it, and the voice lowers them by only 3 to 4 dB.
- To make a chant or crowd sound longer, use a longer real excerpt. Do not loop it.
- Prefer official footage of an event when you have the right to use it, and fetch only the seconds you need.

## Pipeline
- ffmpeg for edits, a motion tool only for motion design (V86).
- Preview first, full render later, in the background (V95).
- Patch the changed seconds (V92). A voice swap is an audio change, not a new render.
- Give each draft a new name. Never overwrite a file that is open.
- If one agent is busy, start another one beside it.

## Filming a website or app
- Step the page's own clock one frame at a time and capture each frame, so 60 fps never drops one.
- Leave motion blur off scrolling text. It makes the words look doubled.
- Fix a bug the camera finds before you film around it.
- Check captions at 5 frames a second against anything that moves behind them.
- Remove every shot where a private or customer name can be read.

## 3D or generated people
- Watch hands, wrists, elbows and feet through the whole move. Look for stretched limbs, detached wrists, sliding feet and doubled people.
- After a fix to one limb, check the body again. A separate arm edit can bend the torso.

## Gate before every draft
1. Freeze and silence detection are clean, or each hit is explained.
2. Words per caption are counted, and no speech is missing a caption.
3. The frame sheet passes: right people, safe zones, no text on faces.
4. Loudness is -14 LUFS and the true peak is -1 dBTP or lower.
5. You looked at the whole thing yourself. No known defect is left.

## After it ships
Keep a log with one row per video: rounds of notes, new rules, and repeats. A repeat is a correction the creator had already given, and it counts as the agent's failure. The goal is one or two rounds and no repeats. The agent keeps this log, never the creator.
