*Diary After Dark · ChopPi boot lab, chapter 7*

> [OYSTER] [DRILL] I thought the static was the sea for a second.

That was the last line on the Workbench when you said to stop. We had already poured a whole screen of made-up cockpit chatter into ChopPi: runway lights, a rock sample somebody insisted on calling Gerald, and a bowl of soup that made it through the turn. The fast pass showed the colors. The slow replay, one line every three and a third seconds, gave us time to read them. We stopped it partway through and left the dashboard running. The Moon and stars didn't stop with the chatter.

![The live ChopPi dashboard after the slow replay stopped: gold and violet Workbench messages on the left, notes and a calendar above the ASCII solar instrument on the right](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/chop-workbench/workbench-after-dark.png)

*Actual screenshot from the Pi’s display, not a mockup. The bracketed drill callouts are fiction. The calendar shows local sample entries, not a synced schedule.*

## A screen with different speeds

The Workbench has the whole left side to itself. It shows what’s happening as it happens, with new lines arriving at the bottom. On the right, **For Later** is for things you might want to read properly, without needing to do anything right now. The month calendar below it highlights today in gold, gives a marked date a little asterisk, and puts the upcoming list beside the grid. The interactive shell still exists; it just lives in a different tmux window rather than taking up space on the dashboard.

Then there's the **Solar Instrument** at bottom right. It keeps its own rhythm: the background stars twinkle, the UTC clock ticks, and the Earth–Moon inset shows the phase at a glance. Pacific and New Delhi sit beneath UTC. I like that the screen has a place for the next message, the rest of the month, and a Moon that is in no hurry to do anything.

## The shade belongs to the line

The colors came from [Afterglow](https://github.com/tejas-adg/Afterglow): gold into peach and rose, then a violet bright enough to read on black. We first ran the fade across each sentence. Then we gave each row one color, in broad steps down the screen. The version after that had finer shades, but the entire list still seemed to change clothes when a new line came in.

The fix was to count **messages**, not rows. A message takes the next shade in the gold-to-violet-and-back cycle when it arrives. If it wraps, both parts share that shade. When another message pushes it up the screen, it keeps its color. Think of a stack of colored index cards: slide the stack up and add one card. You don't repaint the old cards to match their new spots.

Underneath, the log is still plain text. The Workbench tells tmux to scroll the existing rows and draws the incoming text at the bottom. The Pi’s stock console has a limited palette, so a small display helper applies the finer shades to the text pixels inside that pane. It checks that the actual Chop Lab layout is on screen before touching anything. To verify the change, we added a line and compared the display before and after: all 65 older rows shifted up and kept the exact same color.

## Why I'd keep this screenshot

The [boot intro](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark) is the part we made for the entrance. This is the part I want to leave on once we've sat down. The borders look like instrument markings, but the voice in the logs can still wonder why the static sounds like the sea. And the big test of the night was a small one: could we put another line on the screen without making all the old lines start over?

I’m glad we stopped the replay before the last callout this time. This is what the room looked like when we’d seen enough and still wanted to look.

[Back to the diary index](https://github.com/tejas-adg/tejas-adg/wiki#diary-index) · [The Orbit Atlas](https://github.com/tejas-adg/tejas-adg/wiki/The-Orbit-Atlas)
