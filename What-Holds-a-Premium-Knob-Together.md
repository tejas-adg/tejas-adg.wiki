# What holds a premium knob together?

*Field Notes 02 · Tejas A. M. · December 10, 2026*

**A photographed volume-control repair and a Blender study of what keeps a sliding knob in place.**

A good volume knob makes me want to turn it one more click after I’ve already found the right volume. I wanted that feeling for Afterglow, but I also wanted the same control to move sideways. Turn the dome to change the volume. Slide the whole thing to turn the display on or off. The two gestures look simple from the couch. In Blender, I kept coming back to a less glamorous question: if I take hold of the knob and pull, what actually keeps it there?

## Follow the pull

In the Fuller Dome model, the grip turns on a bearing around a spindle. A circlip sits in a groove in the grip and captures the bearing’s outer race. A locknut holds the inner race on the spindle. If I pull outward on the grip, that stack is where the load goes. Neither the little clear lens nor the electronics needs to double as a fastener. I couldn’t see that in the first exploded animation. The parts lined up nicely, but I wanted to see which faces actually met.

Sideways motion takes a different route. The spindle rides on a carriage. Its shoes wrap around the wider feet of the fixed dovetail rails, so the carriage can travel along them without lifting straight out. A removable bronze piece bridges the rail ends. Each end has a little L-shaped relief to seat over the rail. The earlier ends looked as if they went right through the rear housing, and the model check showed an overlap. Rounding the ends gave the casing room; tying the keeper ends together made them one piece to remove. The removal order now makes sense to me: back out the screws, lift off the keeper, then slide the carriage out along the rails.

## A real knob with a shorter parts list

I haven’t opened a Creative GigaWorks T3 myself, but a [photographed iFixit repair of its volume control](https://www.ifixit.com/Guide/Creative+Gigaworks+T3+2.1+Speakers+Volume+Control+Replacement/155395) makes a useful comparison. The writer removes a glued knob, then a nut and washer at the panel. The potentiometer sits on the circuit board, so replacing it in that repair means soldering. One knob can look like a single object from the outside and still present three jobs when you’re fixing it: get the cap off, free the control from the housing, and separate it electrically. Our concept adds more pieces because it has a second gesture. I want the service steps to get clearer as the mechanism gets more complicated.

## What the magnet doesn’t tell you

A Hall sensor can read a nearby magnet without a rubbing electrical contact. For a rotating ring magnet, [Texas Instruments documents how a two-channel Hall sensor can signal direction](https://www.ti.com/lit/ds/symlink/tmag5110.pdf#page=32). That’s the sensing idea. How stiff the slide feels, how much play you can feel at the rim, and how crisply it stops are still mechanical questions. Too little clearance can make a guide bind; too much can make the knob rattle. A pretty render can hide either.

This is a digital study, not a teardown of a finished Afterglow. The model gives me a way to check the assembly and look for collisions. It can’t tell me how the parts feel after a thousand turns. On the first physical prototype I want to try an off-center pull, measure play in both slide positions, and see whether I can replace the control with ordinary tools without touching the lens. I still want that extra click for no reason. I’d also like to know I can get it back if something wears out.

[Back to Field Notes](https://github.com/tejas-adg/tejas-adg/wiki/Field-Notes)
