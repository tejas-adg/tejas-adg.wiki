*Diary After Dark · ChopPi boot lab, chapter 8 · December 8, 2026 (Pacific time)*

The first piece of furniture Chop got was a bed. When we gave him a sleeping pose, Tejas wanted him to actually use that bed. A sleepy face for half a second wasn't going to count. If the dog went to sleep, he should sleep for at least five minutes, in our time.

That was a good test of what we were building. This is a little dashboard on a Raspberry Pi, with a calendar, a live solar system, and a running account of whatever we're working on. It was already useful. But there was room at the bottom of the Workbench for a dog made of punctuation, and once he arrived, Tejas started asking the kinds of questions you'd ask about a room. Where's the window? Why can I see the couch through him? What happens if he knocks the ball into the water?

## One screen, different clocks

The gold and violet borders tell you where one kind of information gives way to another. On the left is the **Workbench**, a notebook that writes its newest line at the bottom. A line gets its shade when it arrives and keeps it as it scrolls. Turning the whole stack a different color every time would make an old event look like a new one.

At the top right, **Reminders for Later** is the note on the fridge. It can be read when you get around to it. Below that, the **Calendar** has a different job: show the month, highlight today, and mark dates with plans so you can tell at a glance where the gaps are. The upcoming list gives the grid a little context. Neither pane needs to blink to prove that it works.

The **Solar Instrument** underneath is the view you can leave running. The big map is the Sun and inner planets; the little views show the Earth and Moon, the Moon's phase, and the wider solar system including Pluto. A clock gives you the time in UTC, Pacific time, and New Delhi time. The faint background glitter is decorative. The positions and clocks, on the other hand, are drawn from the instrument's time and orbital calculation. [The Orbit Atlas](https://github.com/tejas-adg/tejas-adg/wiki/The-Orbit-Atlas) has the wide views and dates we used to test the way the camera frames that map.

Chop lives in the last five rows of the Workbench. He doesn't get another box or border; it's the floor of the room you were already looking at. The work log and the dog have separate space even though they share a pane. The log scrolls above him, and the calendar and sky keep doing their own thing when he's busy.

## A pink ball and a bad idea

![Headless render from the ChopPi ASCII scene showing Chop playing with a ball](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/chops-shop/chop-at-play.png)

*Selected playtime from a deterministic, off-screen render of the live ASCII scene function. It's a vignette, not a recording of the monitor.*

The ball started out as a little pink `(o)` on the floor. Once it rolled, Tejas wanted to see where it went next. Chop now crouches, makes a toss, looks where the ball is going, and walks over. A short throw and a long throw don't cover the same distance or take the same amount of time. Sometimes he brings the ball home in his mouth; sometimes he investigates and leaves it for later. That abandoned ball stays put for the next round.

The bounce is a small piece of stage physics. The first arc rises and falls, the next hops are lower, and the horizontal travel eases into a roll. The number of terminal rows is tiny, so the impression of a bounce comes as much from the shrinking gaps between impacts as from height. The letters in the middle of the ball swap during the flight to give it a bit of spin.

Once in a while, the landing spot is the bowl's current position. Then the ball comes down to the lip instead of taking the usual floor bounces. The bowl throws up a few cyan marks, Chop freezes with round eyes and an exclamation point, and he sprints over faster than he normally walks. The rare landing is intentional; on the live screen you can miss it. Tejas caught it live anyway, which made the tiny surprise worth staging. The render lets us keep another example of it without pretending we recorded his exact moment.

## How to read the furniture

![Headless ASCII render of Chop's furnished corner and his patrol](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/chops-shop/chop-redecorates.png)

*Selected moments from the same animation renderer, including Chop's interactions with the furniture. The little stage runs across the Workbench, not on top of the neighboring panels.*

The window on the far left has a crescent and a light that twinkles. It can be partly hidden by Chop when he gets up, which gives that end of the room some depth. He pads past the bed to take a drink. At the other end there are a lamp and a potted flower, with three flies taking different little loops around it. He can stop under the lamp and reach for the switch, and the lampshade goes from gold to a dim shade or back again. He can sniff the flower, and the leaves and flies pick up their motion when his face gets close. Then he walks right to the edge, looks back, and comes home.

The furniture can also change places. The bowl slides a few characters while the water ripples. The lamp travels a small distance with a paw out against it. The pot nudges sideways and its leaves wobble, with the flies following the new spot. The objects don't snap back to where they began once the animation is over. They keep their new positions through the ball games, then can be shifted again on a later patrol. We had to make the splash aim at the moving bowl, not at a memorized column.

There was a good little correction in here. In the first version, the blank parts of the dog were transparent. He went by the couch and the couch showed through his middle. Now the renderer draws the room first and the dog over it. Between the first and last visible mark on a row of Chop, even his spaces can hide what's behind him. Outside his silhouette, the props still show. As soon as he moves along, the missing piece of couch comes back.

## Give the dog time to sleep

![Headless ASCII render of Chop asleep beside the window in his furnished corner](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/chops-shop/chop-asleep.png)

*An excerpt from a nap. The live curled-up pose lasts 310 real seconds, in addition to the walk in and out.*

It takes a moment to get into the bed. Then Chop stays curled up, with a little breathing change and a `z` that drifts and disappears. His play clock pauses. The Workbench can still get a new line, the month still changes when it should, and the sky keeps moving. We've all had interfaces where the only sign of life is something flashing at us. This one can sit quietly for a while and still give you enough clues to know what's going on.

## What the Pi actually draws

The dog, ball, water, and props are literal characters on a grid. The animation runs in user space: a Python renderer in a tmux pane writes terminal cursor and color commands, and the console turns those characters into pixels on the monitor. A Python scene function takes the elapsed time and the terminal width and gives back the occupied cells, each with a character and a color. The Workbench compares the new scene with the last one and writes only the differences. If a tail moves, it can replace the old tail cell with a space and put the tail somewhere else without repainting the whole screen. The Workbench renderer gives the log its own scrolling region above those cells. Its console color helper still has the job of making the gold-to-violet text colors cleaner than the stock palette. That helper leaves the mascot rows alone.

The patrol eases into and out of each stop. The ball game's choices are seeded per lap, so the inputs for the same moment give back the same pose rather than rolling the dice for every frame. The off-screen renderer uses that same scene function with chosen times; it can pick the rare splash without leaving a camera pointed at the Pi until it happens. The graphics shown here represent the interface, not a second animation hand-drawn for the blog.

The operating system beneath it is still Raspberry Pi OS. There is a useful distinction between making the kernel feel alive and making the part you can see feel like it has a life. The first is about what the system underneath is doing; the second is interface design. This lives on the same real Linux console described in [ChopPi After Dark](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark). The dog in the boot intro asks for ten seconds of your attention, including the signature. The dog under the Workbench is there when you happen to look up.

## The part I'd keep

When we made the first still, Chop had a little hello for Amma. I liked that he had a place to leave it. The same display could tell you what happened, what you might want to do next, where the Moon was, and, for no practical reason at all, whether the dog had switched off his lamp.

For me, that is the difference between making a screen busy and giving it a sense of life. A good cue has a reason and a rhythm: the line that arrives, the water that answers a paw, the lamp that stays dark after you switch it off. After that you can go back to what you were doing. The room will still be there.

[The Workbench After Dark](https://github.com/tejas-adg/tejas-adg/wiki/The-Workbench-After-Dark) · [Back to the diary index](https://github.com/tejas-adg/tejas-adg/wiki#diary-index)

Next in the ChopPi diary: [The Space Around a Little Moon](https://github.com/tejas-adg/tejas-adg/wiki/The-Space-Around-a-Little-Moon).
