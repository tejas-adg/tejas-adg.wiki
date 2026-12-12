# The Last Inch of the Brake Pedal

*December 12, 2026 · Diary After Dark · Personal side project / streaming plan*

The first thing I want my GTA VI co-driver to learn is how to stop a car without making everybody in it nod at once.

There’s a tiny part of a good stop that I love: you’ve made it clear you’re stopping, and just before the wheels quit turning, you ease the pedal a little. You don't creep for half a block. You don't arrive at the line with a little headbutt. I want to see whether I can give a virtual car that same feel. Vice City can wait a minute. The first town on this road trip is an empty test map.

The bigger idea is a slow, role-play Story Mode playthrough, maybe spread over a year, with a local co-driver I can hand the controls to for short stretches. February 15, 2027 is a possible start, not an announced date. If the rest of life is busy, 2028 is fine. This is a plan, not a working driver or a stream schedule.

## First, give it the road

Start in [BeamNG.drive’s Gridmap](https://www.documentation.beamng.com/official_content/levels/), in daylight, with traffic off, one car, and a fixed camera. Give it a straight axis and a stop marker as data. At first, it doesn't have to find a lane or read a minimap. We can give the test runner the car's progress along that axis and its speed through a supported simulator-side interface, if we verify one in the installed version. If not, start with recorded manual runs and a calibrated input replay; don't call replay a closed-loop driver.

The first exercise is forward, release, brake, hold. Then reverse as a **separate** exercise after the car is stopped, with gear and pedal behavior checked for that car. Start with just one steering axis and two pedals. Keep the car, camera, traction conditions, starting position, and target line the same while comparing runs.

**What smooth means:** Use a cubic Bézier to shape a pedal ramp and compare it with a smooth target-speed curve. A pretty pedal curve doesn't guarantee a pretty stop: the car, tires, and terrain decide what actually happens. Track actual speed against the target and ease off near zero only if the stop still lands at the marker. If the car is running out of room, stop the run rather than prioritizing a graceful curve.

One simulation-only starting point is the quintic ease-out `v = v0 × (1 − 10u³ + 15u⁴ − 6u⁵)`, with `u` running from 0 to 1 over the stop window. The ideal curve starts and ends with zero acceleration and zero jerk. At 6 m/s over five seconds, its reference distance is 15 m; that's a test input, not a measured result. The log should tell us how close the simulated car really got, how long it crept before stopping, whether it overshot or rolled back, and how sharply acceleration changed. Plot filtered acceleration and jerk alongside the raw speed and the two pedal commands. Compare a manual reference, the Bézier pedal ramp, and the speed-tracking run under identical conditions.

| Gate | What counts as a pass |
| --- | --- |
| Stationary controller test | Each command maps to the intended control; neutral stays neutral through restart and disconnect. |
| Gridmap straight line | Repeatable launch, braking, and stop at the marker; no long crawl and no throttle/brake fight. Log error and time-to-stop, not just the prettiest take. |
| First handoff | A physical override wins immediately. A stuck sender, stale frame, or cable pull releases automated inputs without waiting on the model. Neutral is not a brake, so the operator must be ready to stop the car in-game. |
| Transfer test | Add one bend, then the same task with screen pixels only. Try GTA V Story Mode on a quiet route before adding traffic or moving to GTA VI. |

The BeamNG data is a teaching aid, not part of the Xbox project. On Xbox, the co-driver sees ordinary gameplay HDMI and presses ordinary controls from outside the console. No game-code edits, no memory inspection, no radio impersonation, no cloud inference, and no Online automation.

## What's on the workbench

A full Xbox pad has [six analog axes](https://learn.microsoft.com/en-us/windows/uwp/gaming/raw-game-controller): two on each stick, plus both triggers. The straight-line exercise can start with throttle and brake; add steering for the loop. Digital buttons aren't automatically safe to drive as logic-level outputs: the first thing to find out is how the controller senses a switch closure.

The reversible Xbox route is the [Xbox Adaptive Controller](https://assets.xboxservices.com/assets/b8/05/b8055a56-827c-48f8-b8ec-2c7aa66ef069.pdf) with its documented inputs. The custom route is an old, known-good stock controller with its original radio intact. Identify the exact board revision before buying a DAC or opening the pad. Record the controller's reference rail, idle, center and end voltages on each axis, look for any pulsed sampling, and verify how the triggers and button returns are sensed. Don't assume the trigger circuit is the same as a thumbstick. Confirm with an input tester before connecting any external driver.

For this job, **four analog channels and real 12-bit acquisition** matter more than a heroic bandwidth number. Four channels let us compare a reference and three signals in one capture; measure the other axes in a second pass. Use a DMM for the DC baseline and the scope for noise, boot transients, and timing.

| Pick | Four-channel scope with its own display | Why I'd choose it |
| --- | --- | --- |
| **Desk: RIGOL DHO914S** | 125 MHz, 12-bit, up to 1.25 GSa/s and 50 Mpts, 7-inch touch display. Peak memory and sample rate are not per channel with everything enabled. Optional logic probe for digital capture; built-in generator on the S model. [RIGOL specs](https://www.rigolna.com/products/digital-oscilloscopes/dho900/dho914s/) · [channel limits](https://eu.rigol.com/eu/Images/DHO900_DataSheet_EN_tcm30-5747.pdf) | My first pick for the controller bench. The knobs and mixed-signal option make it easy to compare a DAC update with what the pad actually sees. |
| **Portable: Micsig STO1004, current Gen 6 revision** | 100 MHz, 12-bit, four analog channels, up to 1 GSa/s and 110 Mpts, 8-inch 1280×800 screen, built-in battery. [Micsig Gen 6 specs](https://www.micsig.com/index.php/STOxilieKUN/6.html) | The same useful measurement class in a battery tablet. Check the exact generation before buying; listings for the same model name don't all match the current spec sheet. |

Keep this to low-voltage controller work. Verify the ground reference before attaching clips, and don't treat a battery-powered scope as proof that its individual channels are isolated. Never defeat protective earth to make a measurement; use a suitable differential probe when the reference calls for it. [Tektronix probe primer](https://www.tek.com/en/documents/whitepaper/abcs-of-probes-primer)

The [TI DAC80508-04EVM](https://www.ti.com/tool/DAC80508-04EVM) stays on the shortlist, not the shopping cart. Its eight outputs can cover six axes *if* the measured signal ranges and loading are compatible. The design should hold the external outputs off through power-up, then apply calibrated neutral values before arming. On loss of a heartbeat, the controller interface must give up control independently of the model. A precision DAC doesn't make a stop feel better if the zero point is wrong.

## Which computer gets the view?

**Use the Acer first.** It's already the Windows BeamNG machine. Its RTX 5070 Ti Laptop GPU can run the local vision experiments, and OBS can use [NVENC](https://obsproject.com/kb/hardware-encoding) for video encoding. Start with a modest capture feed for the driver, then measure median and worst-tail frame age, dropped frames, inference time, and OBS headroom during a private recording. Use the same test scene for comparisons. A capture card's USB feed, the passthrough to the monitor, and the game render are three different things with different limits. Verify the actual capture and passthrough combination rather than assuming the monitor must drop to the inference resolution.

**The dream desk: Mac Studio M5 Ultra.** Apple's [top U.S. configuration](https://www.apple.com/shop/buy-mac/mac-studio/m5-ultra-chip-36-core-cpu-80-core-gpu-512gb-memory-16tb-storage) is a 36-core CPU, 80-core GPU, 32-core Neural Engine, 512 GB unified memory, and 16 TB SSD. The [base Ultra](https://www.apple.com/mac-studio/specs/) starts at 30 CPU cores, 64 GPU cores, 96 GB unified memory, and a 1 TB SSD. The Ultra has dedicated media engines, and OBS supports Apple hardware encoding. It could be a dedicated Xbox capture, inference, editing, and streaming station while the Acer stays the BeamNG test box. It is not a native replacement for the Windows BeamNG setup, and CUDA code does not move to a Mac unchanged. I'd test the same capture device, model, color handling, controller handoff, and OBS scene using a Metal-compatible runtime or Core ML before migrating. It takes measurements, not 512 GB of memory, to justify buying the top one for this job.

Keep the FPGA optional and useful. On either desk, a host can handle local vision and planning while the FPGA handles deterministic output and the watchdog. A [Zybo Z7-20](https://github.com/Digilent/Zybo-Z7-20-HDMI) is appropriate for a separate HDMI crop/resize bench experiment. It's not the centerpiece of the production passthrough. No hardware has been qualified or bought.

## AWS gets the glitter, not the pedals

The show has its own track: violet-and-gold chat cards, a little glow for a Super Chat, and the occasional dramatic title when nothing much is happening. That can all run separately from the driver.

**Planned:** Read eligible YouTube live events through the [official Live Chat API](https://developers.google.com/youtube/data/reference/rest/v3/liveChatMessages/streamList). Use a small AWS worker only while live (an ECS Fargate task is one candidate for the long-lived upstream connection). Normalize and deduplicate events, reject anything not approved for display, and push display-only messages over [API Gateway WebSocket](https://docs.aws.amazon.com/apigateway/latest/developerguide/websocket-api-chat-app.html). Serve the overlay artwork from S3 behind CloudFront. For the dream setup, the clean program goes up once, AWS composites and encodes it, and the cloud sends finished feeds straight to Twitch and YouTube. Local OBS compositing remains a rehearsal option, not the production return path. See [Four Machines, One Night in Vice City](https://github.com/tejas-adg/tejas-adg/wiki/Four-Machines-One-Night-in-Vice-City#the-show-leaves-from-the-cloud). Keep authorization tokens server-side, escape chat as text, and make alerts dismissible. Start with synthetic events and a static fallback. Platform eligibility, API limits, logging, retention, and cost can get their own build note later.

There is no route from chat to the controller. If AWS or the chat feed goes down, the sparkles go dark; the driver and local recording don't care. If the streaming platform goes down too, the local recording can continue.

The first clip I'd publish isn't a trailer. It's one slow lap, one good stop, and a hand back to me, all without a cut.
