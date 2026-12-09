*Diary After Dark · The boot lab, chapter 5*

It started with a dog made of punctuation saying hello at boot. Then I wanted the Pi on the mantel to feel a little more like mission control: a workbench log on the left, a shell on the right, and a corner of the screen that knew where Pluto was. No browser required. We even tried putting the Moon on the main map before giving it its own little window. That turned out to be the decision that made the whole instrument readable.

![Actual ChopPi console capture: an ASCII Sun and four inner planets alongside stacked Earth–Moon and solar-system insets](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/chop-lab-orbit-console.png)

*Actual console pixels, cropped to the instrument. Captured at 04:29 UTC on December 9, 2026. The colors and characters are what the Pi drew.*

**Next chapter:** [The Orbit Atlas](https://github.com/tejas-adg/tejas-adg/wiki/The-Orbit-Atlas) documents the revised instrument and adds a date gallery, Voyager 1, and Halley. This page preserves the original console capture.

## 1. What “live” means here

The Pi reads its UTC clock. There is no live feed, background download, telescope, or prerecorded orbit animation. A compact Python program recomputes the estimate and redraws with **curses** about once a second. The clock on screen shows minutes; most planets don't cross a whole character cell in a minute. If the clock is wrong, the plotted instant is wrong. If the network goes away but the clock is right, the map still works.

| Used for | Source |
| --- | --- |
| Mercury through Neptune | [NASA/JPL Solar System Dynamics, Approximate Positions of the Planets, Table 1](https://ssd.jpl.nasa.gov/planets/approx_pos.html#tables). These are fitted elements and their rates, for 1800–2050. The row displayed as Earth is the Earth–Moon barycenter. |
| Pluto | [Standish and Williams, Orbital Ephemerides of the Sun, Moon, and Planets, Table 8.10.2](https://www.voyagepourproxima.fr/JPL-DE_LE405-Orbital%20Ephemerides%20of%20the%20Sun%2C%20Moon%2C%20and%20Planets.pdf#page=28), same fitted-element convention. The current JPL web table omits Pluto; the earlier published table retains its row. Pluto is a dwarf planet. |
| Earth-to-Moon direction and distance | [Astronomical Almanac approximation reproduced in the NASA technical report, Appendix H](https://ntrs.nasa.gov/api/citations/19890004071/downloads/19890004071.pdf#page=90). A short periodic series estimates longitude, latitude, and horizontal parallax. |

## 2. From a time to a point in space

The clock gives seconds since the Unix epoch. Divide by 86,400 and add 2,440,587.5 for a Julian date, then subtract 2,451,545.0 and divide by 36,525 to get Julian centuries **T** since J2000. The viewer treats UTC as a close-enough proxy for ephemeris time rather than converting it to TDB. That trade is appropriate for this display, not for precise pointing.

Each planet starts with six values: the orbit's size **a**, its eccentricity **e**, its tilt **I**, its mean longitude **L**, the longitude of perihelion **ϖ**, and the longitude of the ascending node **Ω**. For each, evaluate *value at J2000 + rate × T*. Size is in astronomical units (AU); the angular table entries are in degrees. The code converts angles to radians before feeding them to trig functions.

Think of **mean anomaly M = L − ϖ** as the hand on a clock that ticks evenly. A planet in an ellipse doesn't sweep around the Sun at an even angular speed. We wrap M into the equivalent angle near zero and solve **E − e sin E = M** with eight Newton iterations, starting at E = M. In each step, subtract the current equation error divided by **1 − e cos E**. Then the location in the orbital plane is:

```text
x_orbit = a * (cos(E) - e)
y_orbit = a * sqrt(1 - e*e) * sin(E)
```

The **−e** term puts the Sun at a focus, not the center of the ellipse. Next we turn the ellipse by the argument of perihelion **ω = ϖ − Ω**, tilt by **I**, and turn by **Ω** into J2000 ecliptic coordinates. Keeping only X and Y gives the overhead image. Drawing an orbit trace is the same operation with 320 sample angles around the ellipse; the planet sprite gets the one point calculated for the current time.

## 3. Three different scales, on purpose

- **Inner orbits:** The Sun sits roughly a quarter of the way in from the upper-left. The camera tries rotations in **2° steps** and chooses the angle that allows the most zoom while fitting all four current positions. A single zoom factor applies to the whole view. Terminal characters are roughly twice as tall as they are wide, so one horizontal distance takes about twice as many cells as the same vertical distance. Orbit lines can run out of the frame. The camera can jump if another angle wins; this view isn't fixed north-up.
- **Earth–Moon:** At planetary scale the Moon all but shares Earth's character cell. So this panel starts over in kilometers with Earth as the origin. The short lunar series gives longitude and latitude, plus horizontal parallax **p**. The estimated distance is **Earth’s equatorial radius / sin(p)**; the display rounds the result to the nearest thousand kilometers. We approximately align the lunar longitude with the main ecliptic frame, project the vector into the plane and give it the same camera rotation as the main view. The dotted circle is a visual guide; the smaller `o` follows the estimate. It’s a position marker, not a phase indicator.
- **Full solar system:** Pluto and the four giant planets go in with the inner four. A straight AU ruler would bunch Mercury through Mars against the Sun in this tiny box. We keep each body's viewing angle but map its radius using **log(1 + r / 0.20 AU)**. The card says *Distances compressed*. If two real positions round to the same character, a glyph can shift to a nearby empty cell. The **OBJECT 10: SEARCHING...** line is our Easter egg, not a detection. The Sun is the reference point, not one of the nine plotted orbiting bodies.

## 4. How a coordinate becomes punctuation

Each frame starts as a rectangular grid of spaces. A cell holds one printable character and a color role. We paint the orbit dots first, then the sprites, then try nearby spots for each label without writing over another marker. If a pane is too small or two sprites would touch, the renderer can fall back to single-character markers. Curses translates the grid into terminal output. The terminal font is what turns those characters into the pixels you see.

```text
\ | /
 .-.
-(@)-   Sun
 '-'
/ | \
```

**tmux** supplies the layout and the pane titles; Python supplies only the lower-right instrument. The log pane follows a plain-text workbench log, so it stays put when the instrument restarts. The display uses a read-only tmux client on a separate Linux virtual terminal, leaving the normal boot/login console intact. The shell is editable through an authenticated session, not from the unattended monitor. We hid the pink status bar and kept the titles. Nothing here patches the kernel or changes the boot animation.

## 5. Try the captured instant yourself

[Download the instrument source](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/chop-lab-orbits.py) and save it as `orbits.py`. The snapshot mode uses no terminal drawing or extra packages:

```sh
python3 orbits.py --snapshot 85 34 --at 2026-12-09T04:29:00
python3 orbits.py --snapshot 85 34 --at 2026-12-16T04:29:00
python3 orbits.py
```

The first two commands print plain ASCII for the given UTC times; the last starts the live view from a terminal with curses. Use `q` to leave it. Start with the Moon between those two snapshots: it's the quickest way to see why *live* doesn't have to mean *visibly moving every second*. For precision astronomy, use [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/), not a dot in this pane.

[Back to ChopPi After Dark](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark)
