# Tools, renders and speed

Open this before any render, or when somebody says it is slow. Cloud box means any rented machine. Edward uses [Boat](https://boat.dev).

### V56. Heavy renders go to the cloud
- **Do:** Send long or many-format renders to a cloud box, including the first version.
- **Not when:** The job is small (V57).
- **Check:** The plan names the machine. Log seconds for upload, render and download.

### V57. Small jobs stay local
- **Do:** Run a preview, a still, an overlay or an audio change on the laptop when that beats the round trip.
- **Not when:** Another heavy job is already running, or memory is tight.
- **Check:** Time it once. Under about a minute locally means no upload.

### V58. Few, large, full boxes
- **Do:** Fill one box before you start another.
- **Not when:** Work really cannot share a machine.
- **Check:** Log processor use per box. Add a box only above about 90%.

### V59. Replaced by V88: keep boxes warm
- **Do:** This rule once said to leave render boxes running between runs. The newer rule wins: stop them, and keep their snapshots.
- **Limit:** Do not follow this one. It stays here so that the numbers are complete.
- **Check:** See V88.

### V60. When it is slow, find out why now
- **Do:** Measure each step, name the bottleneck, change it, and say plainly where the time went.
- **Limit:** It is never a reason to skip checks.
- **Check:** The answer has seconds for each step and one change you made.

### V61. A fast preview and a measured estimate
- **Do:** Work in this order: a sheet of still frames, a live preview in the browser, a quick low-resolution draft of about 540p, then one final batch after approval. Iterate on one format only. Give an estimate from the last measured run.
- **Limit:** Never call a preview final.
- **Check:** A preview exists within minutes of any big change.

### V62. Use the machine and measure it
- **Do:** Use the available processor cores for a local render, and keep memory healthy.
- **Not when:** The job is heavy. Send it away (V56).
- **Check:** Record workers, time, processor use and memory for the run.

### V63. Check the latest versions first
- **Do:** List the live models and tool versions, and read the change notes, before you build.
- **Not when:** A project pins a version so that renders repeat. Upgrade that on purpose.
- **Check:** The versions you used are in the log.

### V64. Report time and cost with real numbers
- **Do:** When asked, answer in one line per run: minutes, machines, cost.
- **Not when:** Nobody asked. Do not add an essay about cost.
- **Check:** The numbers come from the run log or the bill, not from memory.

### V86. Basic edits are ffmpeg
- **Do:** Use ffmpeg for cuts, joins, crops, overlays and audio. Use [HyperFrames](https://github.com/heygen-com/hyperframes) only for real motion design: moving type, animated layouts, lyric videos.
- **Not when:** A project already lives in HyperFrames. Leave it until the next real rebuild.
- **Check:** Name the motion that needs a motion tool. If you cannot, use ffmpeg.

### V87. Make the smallest change that works
- **Do:** Change the one line, caption or segment that was asked about. No restyling and no extra versions.
- **Not when:** The whole cut was rejected. Say that you will rebuild it, then do so.
- **Check:** Compare before and after. Undo anything the request did not name.

### V88. Leave nothing running
- **Do:** Stop every cloud box, local server, preview and background job as soon as it has no work. Stopping is not deleting.
- **Not when:** More work for it arrives in the next few minutes.
- **Check:** After each batch, list what still runs. The list is empty or explained.

### V92. Patch the seconds
- **Do:** Re-encode only the changed window, aligned to keyframes with about 1 s on each side. Copy the rest and join the parts. For an audio change, rebuild the mix and copy the picture with `-c:v copy`.
- **Not when:** This is the first final of a format. If a cut moves everything after it, cut again but still copy the untouched parts.
- **Check:** Keep clean masters without subtitles. The untouched parts are stream copies.

### V95. Preview first, render in the background
- **Do:** Show 10 to 20 s of the changed moment, or one still, within seconds. Start full renders only after the creator has seen it. Long jobs run in the background so the conversation goes on.
- **Not when:** A full render is already running. Let it finish, but still show the preview.
- **Check:** The preview file name says PREVIEW, and one line says what is running.

### V102. Draft generated video small
- **Do:** Start each generated shot as a 480p draft, several takes at once, with a start picture and an end picture for a transition. If the change looks strange, draw the middle picture and split the move in two.
- **Not when:** The creator approved the take. Then finish that take in full quality.
- **Check:** No full-quality render exists for a shot nobody approved. If the model has a draft mode, it was on.
