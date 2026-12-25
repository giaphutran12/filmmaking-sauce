# Filmmaking Sauce

Two separate things live here:

- **54 `film-*` skills:** an unofficial, source-attributed collection of original agent skills inspired by filmmaking techniques shared publicly by Adrian Per (@omgadrian).
- **3 `edward-*` skills:** Edward Tran's own rules for video, pictures and interfaces. They do not come from Adrian Per, and Adrian Per did not write or endorse them.

Use them to produce stronger short films, vlogs, and educational videos without merely copying another creator's look.

**v0.3: 57 named skills.** The three Edward skills are new in this version. For the Adrian Per material, this project independently enumerated all 121 distinct newsletter posts in [the public sitemap](https://omgadrian.beehiiv.com/sitemap.xml) on 2026-12-22. Written text was available for 120; one remains unavailable. Every URL has a specific review disposition and summary in the coverage manifest. Spotlights, repeating ideas, announcements, and linked-media-only posts do not automatically become new skills.

| Coverage | Result |
|---|---:|
| Public newsletter sitemap entries | 121 |
| Written material reviewed | 120 |
| Unavailable article text | 1 |
| Skills from the Adrian Per material | 54 |
| Edward's own rule skills | 3 |
| Total skills | 57 |
| Independent audiovisual reviews | 0 |
| Public video links cataloged | 12 |

The Adrian Per part is a review of accessible written evidence, not of every image, linked tutorial, private workshop, paid course or creator video. The video catalog has metadata-only and target-unavailable statuses. No original media, transcripts, article copies or paid assets are included.

## How to use

Each folder in `skills/` is a self-contained Codex skill. Read an applicable `SKILL.md` directly or install that skill folder in your agent's supported user-skill directory (for Codex, usually `~/.codex/skills`). Do not overwrite an existing skill without reviewing the difference. Restart or refresh the agent's skill discovery if needed.

For example, give your agent `$film-paper-edit` when planning an edit, then `$film-motion-match` for continuity-sensitive shots and `$film-export-readback` for final verification. The general steps never authorize external publication or changing source footage.

## Edward's own rules

These rules came from corrections on real drafts. Each one says what to do, where it stops and how to check it. The 103 video rules keep their numbers, V01 to V103, and each number appears once across the three skills. Some are personal taste, such as yellow subtitles, so choose your own values if you are not working for Edward.

| Skill | Purpose |
|---|---|
| [edward-video-rules](skills/edward-video-rules/SKILL.md) | Voice, captions, cuts, story, formats, renders and review, with a taste scale and a first-shot playbook. |
| [edward-image-rules](skills/edward-image-rules/SKILL.md) | Stills, generated pictures, cut-outs, carousels and site images. |
| [edward-design-rules](skills/edward-design-rules/SKILL.md) | Interfaces and web pages: phone and computer, tokens, hit areas, labels and proof of use. |

Start with the [first-shot playbook](skills/edward-video-rules/references/first-shot-playbook.md). Each of these skills has a `references/` folder, so install the whole folder and not only `SKILL.md`. Install all three together, because they point to each other.

To cut a first draft from footage and a real voiceover, see Edward's separate open-source tool [content-machine](https://github.com/giaphutran12/content-machine).

## Skills from the Adrian Per material

| Skill | Purpose |
|---|---|
| [film-purpose-brief](skills/film-purpose-brief/SKILL.md) | Define a video’s emotional goal, viewer takeaway and decision filter before planning shots. |
| [film-story-tension](skills/film-story-tension/SKILL.md) | Build a strong story arc with an honest stake and a payoff from real footage. |
| [film-paper-edit](skills/film-paper-edit/SKILL.md) | Plan each narration beat against its necessary footage before filming or editing. |
| [film-shot-grammar](skills/film-shot-grammar/SKILL.md) | Choose the right framing scale and angle for the story function rather than maximizing shot variety. |
| [film-detail-broll](skills/film-detail-broll/SKILL.md) | Use meaningful small actions and objects to make a broad idea concrete. |
| [film-motion-match](skills/film-motion-match/SKILL.md) | Make cuts feel continuous by editing during a matched movement across angles. |
| [film-swell-contrast](skills/film-swell-contrast/SKILL.md) | Create a motivated audio swell or quiet-to-loud moment with contrast. |
| [film-rhythm-first](skills/film-rhythm-first/SKILL.md) | Use a rhythm map to plan the timing of a music-led sequence without cutting mechanically. |
| [film-vertical-framing](skills/film-vertical-framing/SKILL.md) | Shoot and crop vertical footage natively with purposeful placement and safe regions. |
| [film-location-scout](skills/film-location-scout/SKILL.md) | Scout a filming location at the intended shoot time before planning final coverage. |
| [film-solo-focus](skills/film-solo-focus/SKILL.md) | Verify focus before filming yourself without a camera operator. |
| [film-hook-payoff](skills/film-hook-payoff/SKILL.md) | Design an opening that works visually and audibly and delivers an honest promise. |
| [film-story-before-effects](skills/film-story-before-effects/SKILL.md) | Lock a coherent cut before motion graphics, effects or typography. |
| [film-original-voice](skills/film-original-voice/SKILL.md) | Analyze references by their mechanism and tell a distinct story in the creator's own perspective. |
| [film-footage-ingest](skills/film-footage-ingest/SKILL.md) | Organize new recordings and editing iterations so projects remain searchable and recoverable. |
| [film-rough-storyboard](skills/film-rough-storyboard/SKILL.md) | Use a compact visual plan to prevent overplanning and preserve room for discovery. |
| [film-deliberate-repetition](skills/film-deliberate-repetition/SKILL.md) | Improve by finishing small projects and changing one decision at a time. |
| [film-lens-intent](skills/film-lens-intent/SKILL.md) | Choose focal length and camera position to control context, perspective and visual emphasis. |
| [film-phone-exposure](skills/film-phone-exposure/SKILL.md) | Configure phone video recording for intentional motion and stable exposure without assuming every phone supports the same codec or controls. |
| [film-osmo-pocket-3](skills/film-osmo-pocket-3/SKILL.md) | Set a deliberate DJI Osmo Pocket 3 capture baseline for controlled log footage, checking lighting and grading compatibility. |
| [film-consistent-white-balance](skills/film-consistent-white-balance/SKILL.md) | Prevent unwanted color shifts between shots by locking and testing scene white balance. |
| [film-text-occlusion](skills/film-text-occlusion/SKILL.md) | Compose an original typography system with text behind a filmed subject using controlled layer separation. |
| [film-small-space-coverage](skills/film-small-space-coverage/SKILL.md) | Get varied cinematic coverage from one ordinary room without pretending it is multiple locations. |
| [film-match-voiceover-dialogue](skills/film-match-voiceover-dialogue/SKILL.md) | Capture narration to blend naturally with on-camera speech using a consistent microphone chain. |
| [film-sync-external-audio](skills/film-sync-external-audio/SKILL.md) | Record clean external audio for an event and synchronize it to multiple camera angles. |
| [film-export-readback](skills/film-export-readback/SKILL.md) | Choose a clean master and test an export against its actual publishing destination and source timeline. |
| [film-review-craft-vs-reach](skills/film-review-craft-vs-reach/SKILL.md) | Use separate pre-publication craft review and later audience-performance review to improve future edits. |
| [film-repeatable-series](skills/film-repeatable-series/SKILL.md) | Define a recognizable short-form series grounded in a creator's actual life and recurring audience needs. |
| [film-grade-consistency](skills/film-grade-consistency/SKILL.md) | Use restrained color decisions and diagnose timeline-to-export differences without guessing the cause. |
| [film-vertical-depth](skills/film-vertical-depth/SKILL.md) | Use camera height, center weighting and depth cues to keep moving subjects readable in tall video. |
| [film-idea-from-observation](skills/film-idea-from-observation/SKILL.md) | Turn a personal observation into a practical voiceover or short-film outline rather than starting with generic trend prompts. |
| [film-vertical-graphic-layout](skills/film-vertical-graphic-layout/SKILL.md) | Compose vertical hooks and captions with visible eye-line hierarchy and interactive UI margins. |
| [film-show-the-tool-in-use](skills/film-show-the-tool-in-use/SKILL.md) | Build reviews and process videos around an actual use case rather than unsupported features or generic B-roll. |
| [film-video-postcard](skills/film-video-postcard/SKILL.md) | Make a compact visual memory of a real place, feeling or small journey using deliberate coverage. |
| [film-brand-fit](skills/film-brand-fit/SKILL.md) | Screen a proposed branded creative project for audience fit, authentic claims and the scope of rights before making a recommendation. |
| [film-archive-and-present](skills/film-archive-and-present/SKILL.md) | Combine authentic archival and current visuals to tell how a person, process or place changed over time. |
| [film-one-take-monologue](skills/film-one-take-monologue/SKILL.md) | Create an authentic direct-to-camera monologue from simple talking points without forcing elaborate edits. |
| [film-local-documentary](skills/film-local-documentary/SKILL.md) | Plan a respectful short documentary about a real place, person or local business and ground the story in observation. |
| [film-visual-mood](skills/film-visual-mood/SKILL.md) | Coordinate lighting, color and sound to express the intended feeling rather than chasing a generic cinematic look. |
| [film-dynamic-static](skills/film-dynamic-static/SKILL.md) | Plan a meaningful mix of locked-off compositions and moving coverage, with movement serving a visual or narrative function. |
| [film-wordless-story](skills/film-wordless-story/SKILL.md) | Build a comprehensible short visual story that does not depend on spoken exposition. |
| [film-gear-upgrade-evidence](skills/film-gear-upgrade-evidence/SKILL.md) | Determine whether an actual filmmaking limitation requires different equipment or can be solved through technique. |
| [film-batch-production](skills/film-batch-production/SKILL.md) | Schedule an efficient, sustainable writing, filming, editing and delivery pipeline around actual project deadlines. |
| [film-sustainable-practice](skills/film-sustainable-practice/SKILL.md) | Structure creative work to preserve energy and return to projects with a useful review perspective. |
| [film-log-exposure](skills/film-log-exposure/SKILL.md) | Assess log footage exposure with a test, avoiding assumptions about a particular camera's visual settings. |
| [film-visual-metaphor](skills/film-visual-metaphor/SKILL.md) | Translate an abstract thought into a concrete repeated action or object without making the story misleading. |
| [film-production-budget](skills/film-production-budget/SKILL.md) | Prepare a production quote from actual phases, deliverables and usage scope rather than an arbitrary video price. |
| [film-log-grade](skills/film-log-grade/SKILL.md) | Apply a color-managed log-to-delivery grading workflow and use measured contrast rather than indiscriminate saturation. |
| [film-one-hour-practice](skills/film-one-hour-practice/SKILL.md) | Use a focused filming exercise to turn theory into a completed, reviewable short. |
| [film-visual-juxtaposition](skills/film-visual-juxtaposition/SKILL.md) | Create narrative meaning through a contrast between two real images, actions or moments. |
| [film-layered-lighting](skills/film-layered-lighting/SKILL.md) | Plan separate subject and background lighting when a portrait or talking shot lacks depth. |
| [film-macro-detail](skills/film-macro-detail/SKILL.md) | Capture a useful close detail with accessible equipment and verify practical minimum-focus distance. |
| [film-recording-preflight](skills/film-recording-preflight/SKILL.md) | Prevent unusable takes by verifying actual recording, audio and storage before filming. |
| [film-reference-shot-study](skills/film-reference-shot-study/SKILL.md) | Study a reference camera choice and reproduce the transferable technique in original practice footage. |

## Quality checks

Run `python3 tests/validate_skills.py` to validate the manifest, YAML frontmatter shape, references, coverage and file allowlist. It also checks that each rule from V01 to V103 appears exactly once. The 54 `film-*` skill files were additionally checked with the Codex skill creator validator; the three `edward-*` skills were not. These are structural checks, not evidence of improved viewer engagement or perfect tool-specific performance. Each output needs verification against actual footage, environment and platform requirements.

## Sources and attribution

The links below are for the Adrian Per material. [SOURCES.md](SOURCES.md) also says where Edward's rules come from.

- [Source-to-skill matrix](SOURCES.md)
- [Full newsletter coverage ledger](coverage.json)
- [Partial video catalog](video-coverage.json)
- [AP Creative Community Newsletter](https://omgadrian.beehiiv.com/archive)
- [Creator's free resources](https://www.omgadrian.com/newsletterdownloads)
- [Creator's own site](https://www.omgadrian.com/)

Respect the original work and visit the official resources for original tutorials and courses. This independent collection is not affiliated with or endorsed by Adrian Per.

## License

The original text and code in this repository are MIT-licensed. This license does not grant rights to Adrian Per's writing, recordings, brand, paid products or other third-party material.
