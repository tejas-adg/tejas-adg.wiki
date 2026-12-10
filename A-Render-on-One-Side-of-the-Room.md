# A render on one side of the room

*Field Notes 01 · Tejas A. M. · December 10, 2026*

**How a Raspberry Pi tracked a Blender render across my living room, and what a 37-watt reading taught me about choosing what to measure.**

I was walking around the living room when I realized what we’d made. On one side, the Acer was rendering a little metal switch in Blender. On the other, a Raspberry Pi was telling me how far the render had got. I didn’t have to lean over the laptop or ask anybody whether it was still working. I could walk past and glance at the number. It felt like the home lab I’d wanted long before I knew exactly what I’d put in one.

The render was a walkthrough of the Fuller Dome switch for Afterglow. The laptop had the scene and the graphics card. The Pi didn’t have to know how to render a frame. It just needed to know how many there were, how many were done, and how long the recent ones had taken. The Acer sent that information over SSH. The Pi turned it into one line I could read from the couch.

## The number that turned into a question

I asked to put GPU watts between the elapsed time and the estimate. Take a reading every five seconds, I figured, and average the three readings for the next Workbench update. Then I saw **37 watts**. Earlier I’d seen the same GPU cross 100. Had I left most of the machine sitting idle?

The denser spot check told a better story. Over one short sample, utilization reached 95% and power reached 106 W. The same sample averaged 49% utilization and 64 W, with individual power readings dipping to about 20 W. At the time Blender was finishing a frame in about 0.42 seconds. The machine could spend some of that time rendering on the GPU and some preparing the next frame or writing an image. Sampling every five seconds made it easy to catch several quiet moments and miss the bursts.

I changed the line to show **W max**, the highest of the three readings, not the highest the GPU necessarily hit in those 15 seconds. It’s a better glance at how hard the GPU is working when I catch it busy. Seconds per frame is still the number I’d use to decide if the render has slowed down. Neither number has to explain everything.

## It felt like a room, not a dashboard

I wanted the bar to go somewhere when it finished. A line vanishing at 100% tells me less than a line I can still see a few notes back. So the completed bar joins the Workbench notebook and scrolls away with the rest of the day. It belongs to that running session; it doesn’t need to survive a reboot.

If you want to make your own version, start with two numbers: completed units and total units. Let the machine doing the work report them. Let the second machine show them. Then decide which question that display should answer when you look up. The portable Chop’s Shop sender and an example are in [A Place for Progress](https://github.com/tejas-adg/chops-shop/wiki/A-Place-for-Progress). [NVIDIA’s utilization documentation](https://docs.nvidia.com/deploy/nvidia-smi/index.html#utilization) explains what the GPU’s percentage measures; the wattage here is from one render on my laptop, not a benchmark.

I used to think a home lab would announce itself with a rack and a room full of fans. Mine finally felt like one when I walked to the other side of the room and could see, without touching anything, that the machine was still making something.

[Back to Field Notes](https://github.com/tejas-adg/tejas-adg/wiki/Field-Notes)
