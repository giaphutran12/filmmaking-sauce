# Formats, safe zones and export

Open this before any export or upload. The numbers below the rules were read from platform help pages and third-party measurements on 2026-11-30. Nobody checked them on a phone in that pass, and platforms change, so look again before an important upload.

### V49. LinkedIn 4:5 comes first
- **Do:** Render a 1080x1350 version first and keep everything important inside x 60 to 1020 and y 135 to 1215. Edward posts mostly on LinkedIn. Put your own main platform first.
- **Not when:** The piece is for someone who posts elsewhere. Then their platform leads.
- **Check:** The 4:5 file is first on the render list and passes the safe box check.

### V50. The bottom third is dead
- **Do:** On 9:16 and 4:5, put nothing important in the bottom third. The last subtitle line sits at about 58 to 62% of height and never below 64% (y 1229 of 1920, y 864 of 1350).
- **Not when:** The format is 1:1 (about 82%) or 16:9 (about 85%, or 80% for LinkedIn).
- **Check:** Check the first 3 s, the middle of every text item and the last 3 s against the safe zone.

### V51. Look up the platform rules yourself
- **Do:** Know the basics. Read official pages for size, length and loudness. Do not make the creator explain them.
- **Not when:** This file already answers it and is recent. Research only the gap.
- **Check:** The plan names the source of each number.

### V52. Render each format natively
- **Do:** Deliver 9:16, 4:5, 1:1 and 16:9, each composed for its own frame. Put the platform in the file name.
- **Not when:** The creator does not use that platform. Letterboxed copies are only a stopgap.
- **Check:** The delivery table has one row per format, with no bars.

### V53. Make a small copy for chat
- **Do:** If the video will be sent in a chat app, add a 720p copy. Edward's target for Zalo is under 25 MB.
- **Limit:** 25 MB is a personal target. No published source gives it as a limit. For full quality, send the master as a file.
- **Check:** Read the file size and the height.

## Numbers to start from

**9:16 master, 1080x1920.** Keep text and faces inside y 288 to 1248. Keep x inside 120 to 888 above y 840, and 120 to 780 below it, where the app buttons sit. TikTok can cover up to 53% from the bottom when an extra card and a long caption are attached.

**4:5 master, 1080x1350.** Keep content inside x 60 to 1020 and y 135 to 1215. Cover text belongs in the middle, because profile grids crop the sides.

**Feeds crop your file.** A 9:16 video loses about 285 px at the top and bottom in the Instagram feed, about 150 px in the LinkedIn feed, and about 240 px on the Instagram profile grid.

| Export | Value |
|---|---|
| Video | H.264 High, yuv420p, BT.709, 30 fps constant, closed GOP of about 2 s, fast start |
| Bitrate | 8 to 12 Mbps at 1080p |
| Audio | AAC-LC, 48 kHz, stereo |
| Loudness | -14 LUFS integrated, true peak -1 dBTP or lower. This is common practice, not an official number from every platform |
| Captions | One layer. If subtitles are burned in, turn platform captions off |
| Watermarks | None from another app |

Measure the finished file: `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`. A one-pass loudness filter can miss by more than 1 dB, so measure after it.

Published subtitle guidance asks for roughly 56 to 62 px on a 1080 px wide frame. Edward's smaller size is a choice of taste. Test it on a phone at arm's length.

Official pages: [YouTube upload encoding settings](https://support.google.com/youtube/answer/1722171) and [three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877).
