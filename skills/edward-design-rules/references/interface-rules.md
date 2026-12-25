# Interface rules

V78 comes from the video rulebook. D numbers were added here for rules Edward gave while building web products.

### V78. Tools behave like normal apps
- **Do:** Even a small helper tool supports the standard shortcuts, such as undo and redo.
- **Limit:** There is no exception.
- **Check:** Open the tool and press undo, then redo. Both work.

### D01. Phone and computer, both
- **Do:** Build and check every visible change at 360 px wide by touch, and on a computer.
- **Not when:** The owner agreed to skip one of them before the work began.
- **Check:** One screenshot at 360 px and one at desktop width. Nothing is cut off, and every control works by touch.

### D02. Use the project's tokens
- **Do:** Take colour, spacing, type and radius from the existing scale. If a token is missing, add it once to the theme and reuse it.
- **Not when:** The project has no tokens yet. Create the small set first.
- **Check:** Search the change for one-off values such as raw hex colours or odd pixel sizes.

### D03. No dead pixels between clickable items
- **Do:** In a menu, tab bar or list, every pixel between two neighbours belongs to one of them. Put the space inside the item as padding, or extend the hit area invisibly.
- **Not when:** The items are not neighbours in one group.
- **Check:** Move the pointer slowly across the group. The hover state never drops out.

### D04. Start from a proven interface, then improve it
- **Do:** Find the product people already know for this job. Study its controls, order, shortcuts and spacing. Keep what works, fix what does not, and use your own colours and font. Do not copy its logo, artwork or code.
- **Not when:** No good product exists for the job.
- **Check:** The brief names the reference and lists what you kept, changed and dropped.

### D05. A one-line label stays on one line
- **Do:** Buttons, tabs and navigation labels never wrap. Measure the text before you ship.
- **Not when:** The text is a sentence or a paragraph.
- **Check:** An automated test fails when a marked label wraps at any supported width.

### D06. Words are concrete
- **Do:** One idea per line, facts and numbers instead of adjectives, one clear action. No em dashes.
- **Not when:** It is a quote or a legal text.
- **Check:** Search for em dashes and vague praise. Replace each one with a fact, or delete it.

### D07. Done means someone used it
- **Do:** Open the real thing, click through the change, and keep screenshots. Passing tests do not finish a visible change.
- **Not when:** The change cannot be seen.
- **Check:** The screenshots show the finished flow, and you looked at them.

### D08. Best so far, never best ever
- **Do:** Call a design the current best and name the next improvement.
- **Not when:** The owner has closed the topic.
- **Check:** The hand-over has one next improvement and the reason for it.

### D09. Stay quiet while the owner iterates
- **Do:** While they comment on a design, report only a choice made, a preview that is ready, or a blocker.
- **Not when:** Something could be lost or go public.
- **Check:** No message only repeats what they can see on the screen.
