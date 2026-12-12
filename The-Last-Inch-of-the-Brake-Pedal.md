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


## The desk decisions, in order

*December 12, 2026. This appendix records the working choices; prices are snapshots in U.S. dollars, before tax and shipping. Nothing was ordered. The earlier maxed-out Mac spec is the starting thought experiment, not the current configuration.*

### 1. From the Arachnid to a parts-built tower

The [dream desk sketch](Four-Machines-One-Night-in-Vice-City) started with an ORIGIN Arachnid and a fully optioned Mac Studio. The Series X, portable Acer, Alienware, and upper Acer V277 are already here. The two portrait Odyssey Ark displays and The Frame are part of the room plan, not required for the first stream.

- **ORIGIN benchmark:** $11,508 for the configured Arachnid, or **$11,707.99** with the separate Windows 11 Pro allowance. Core Ultra 9 285K, factory-liquid RTX 5090 32 GB, 64 GB DDR5, 2 TB boot and 4 TB project storage, and the builder's Corsair HX1200i. This is the earlier promotion quote, not today's checkout price.
- **DIY brief:** Keep the Ultra 9, a liquid 5090, 64 GB in two sticks, 6 TB across two SSDs, and Windows 11 Pro. Pull forward the parts that can survive several rebuilds: the roomy black **Corsair 9000D RGB AIRFLOW** and the **Seasonic PRIME TX-1600 ATX 3.1**, with its [12-year warranty and native 12V-2×6 cable](https://seasonic.com/atx3-prime-tx/). The case can take a second **Mini-ITX** system with its own small PSU, not a second full-size board. That's future room, not another system to buy today.

| DIY part | Saved choice | Listed price |
| --- | --- | ---: |
| CPU | Intel Core Ultra 9 285K | $629.99 |
| Board | ASUS ROG Maximus Z890 Hero | $496.26 |
| GPU | MSI RTX 5090 SUPRIM LIQUID SOC 32 GB | $7,199.99 |
| RAM | Corsair Vengeance RGB, 64 GB (2 × 32 GB), DDR5-5600 CL40 | $1,039.99 |
| Boot SSD | Samsung 9100 PRO 2 TB, PCIe 5.0 | $379.99 |
| Project SSD | Samsung 990 PRO 4 TB, PCIe 4.0 | $699.99 |
| Power | Seasonic PRIME TX-1600 ATX 3.1 | $559.99 |
| OS | Windows 11 Pro retail USB | $198.99 |
| | Newegg Builder discounts at the time | −$30.00 |
| | **[Newegg Build List](https://newegg.io/6c2a350)** | **$11,175.19** |
| Case | [Corsair 9000D RGB AIRFLOW, black](https://www.corsair.com/us/en/p/pc-cases/cc-9011273-ww/9000d-rgb-airflow-super-full-tower-pc-case-cc-9011273-ww) | $519.99 |
| CPU cooler | [ARCTIC Liquid Freezer III Pro 360 A-RGB](https://www.newegg.com/p/2YM-004H-00079), separately listed | $169.98 |
| | **DIY tower estimate** | **$11,865.16** |

The MSI saved **$300** against the initial Gigabyte liquid 5090. The whole DIY tower still came in **$157.17 above** ORIGIN plus Pro. At those other prices the GPU would need to be **$7,042.82** to tie. The memory entry is a price placeholder; I'd recheck a board-validated 64 GB DDR5-6400 CL32 kit instead of paying four figures for 5600 CL40. We saved the list rather than loading a Newegg cart. Newegg was out of the black 9000D, so one case was staged in Corsair's cart without checkout. The public link goes to the case itself.

Keep the GPU's sealed cooler and an independent ARCTIC CPU loop for the first build. The [independent ARCTIC Pro test](https://www.tomshardware.com/pc-components/liquid-cooling/arctic-liquid-freezer-iii-pro-review/2) makes a better case for that choice than filling every radiator slot. If custom plumbing becomes its own project later, [Corsair Hydro X](https://help.corsair.com/hc/en-us/sections/360004037552-Custom-Liquid-Cooling-Hydro-X-Series) is a reasonable starting ecosystem. For EK, check spares and who actually handles the warranty for that part; [LM TEK took over EK brand operations](https://www.ekwb.com/news/ek-brand-transition-lm-tek-d-o-o-the-home-of-ek-brand-takes-over-operations/). See [The Tower We Could Build Ourselves](The-Tower-We-Could-Build-Ourselves) for the slot map, fit checks, and the full parts reasoning.

### 2. Buy breadth first; capture on the Acer first

The original $29,799 Mac was a top chip with maxed memory and storage. The working pick is the [36-core CPU / 80-core GPU M5 Ultra](https://www.apple.com/shop/buy-mac/mac-studio/m5-ultra-chip-36-core-cpu-80-core-gpu-96gb-memory-1tb-storage), keeping the included **96 GB and 1 TB**, quoted at **$6,799**. That's $23,000 below the maxed configuration and **$5,066.16 less up front** than the DIY tower at the recorded prices. Buying both later at the same prices wouldn't change the combined cost.

**Mac first** opens up Xcode, the iPhone/iPad share-sheet project, and a separate editing desk. The 1 TB internal drive is a reason to plan external SSD space for active projects, not a reason to buy 16 TB from day one. **Tower first** would make sense if the Acer cannot run BeamNG, OBS, and the local co-driver together without missed frames or late inputs at the settings I want. The 5090 brings CUDA headroom and replaceable parts; it doesn't open a new platform. The first purchase in this comparison buys a new capability rather than an unmeasured reduction in rendering time.

The [Elgato 4K X](https://www.elgato.com/us/en/p/game-capture-4k-x) was budgeted at **$249.99**, not purchased. The Series X sends HDR10 to its HDMI input. HDMI passthrough keeps HDR10 on the Alienware, while USB sends the capture feed to a computer. [Elgato says the 4K X tone-maps that USB feed to SDR before it reaches a Mac](https://help.elgato.com/hc/en-us/articles/23479175821069-Elgato-Game-Capture-4K-X-Supported-Resolutions-and-Frame-Rates). So the **Windows Acer is the starting capture host**. It can use a supported Windows HDR mode for a local master; the Mac can edit the file later. HDR gameplay, HDR recording, and HDR delivery to viewers are three separate choices.

### 3. A little facecam, a little soft light

| Option | Observed price | Why it stayed or went |
| --- | ---: | --- |
| [Elgato Facecam Neo](https://www.elgato.com/us/en/p/facecam-neo) | $39.99 listed; retailer checkout not verified at that price | **Selected.** 1080p60 is plenty for the corner of a gameplay scene. |
| [Logitech StreamCam](https://www.logitech.com/en-us/shop/p/streamcam.960-001281) | $99.99 listed | Same 1080p60 target, $60 above the Neo listing. [C922](https://www.logitech.com/en-us/shop/p/c922-pro-stream-webcam) does 60 fps at 720p, so it misses the full-HD floor. |
| [Logitech MX Brio](https://www.logitech.com/en-us/shop/p/mx-brio-4k-webcam.960-001554) | $169.99 listed | 4K30 or 1080p60. Better fit if the camera often fills the picture. |
| [Elgato Facecam 4K](https://www.elgato.com/us/en/p/facecam-4k) | $199.99 listed | 4K60 over USB 3 in MJPEG; [HDR camera modes top out at 30 fps](https://help.elgato.com/hc/en-us/articles/37611351550609-Elgato-Facecam-4K-Technical-Specifications). Detail for full-screen camera shots and crops, not a requirement for the first stream. |
| [Logitech Litra Glow](https://www.bestbuy.com/product/p/6493239) | $59.99 listed | A compact diffused panel; the lower-cost light option. |
| [Elgato Key Light Neo](https://www.elgato.com/us/en/p/key-light-neo-black) | $89.99 listed | **Selected.** Brighter on a [5 V / 3 A supply](https://help.elgato.com/hc/en-us/articles/25946490270477-Elgato-Key-Light-Neo-Brightness-Information) and matches the Neo camera setup. |

The **Facecam Neo + Key Light Neo** total is **$129.98 at listed prices**, about **$379.97** with the 4K X. Elgato directs webcam shoppers to a retailer; one direct checkout for the pair wasn't confirmed. Start with the light just above eye level and off to one side. It can sit somewhere other than the top of the display, which matters on a tall stack. Or try a lamp bounced off a white wall before buying anything.

The Nikon D5100 is out of the streaming plan. It isn't on [Nikon's Webcam Utility list](https://www.nikonusa.com/content/webcam-utility); its mini-HDMI Live View would be an experiment, not a verified continuous 1080p60 replacement. No second HDMI capture device budgeted.

### 4. One upload from the Acer

A camera's USB resolution doesn't set the home upload rate. OBS can shrink a large camera image into a corner and encode one 1080p60 program. For a private wired rehearsal, start with that and measure sustained upload, dropped frames, and latency. [Twitch's standard 1080p60 guidance](https://help.twitch.tv/s/article/broadcasting-guidelines?language=en_US) is 6 Mbps video; I'd aim for at least 10 Mbps of stable upload for a feed at that bitrate. [YouTube's recommendations](https://support.google.com/youtube/answer/2853702?hl=en) are 12–17 Mbps at 1080p60 and 35–50 Mbps at 4K60, depending on the codec. These are planning targets, not measured home speeds.

When the cloud pipeline is ready, the Acer sends **one clean feed** sized for the quality we want to preserve. AWS adds the overlays and sends separately encoded feeds directly to Twitch and YouTube, subject to each platform's supported modes. The upload from home is the one source feed, not the sum of the two destinations. Keep the local HDR master and the co-driver independent of that decision.

## The upper screen: Neo pair or Studio Display?

The existing **27-inch Acer V277** is the screen ChopPi drives at **1920 × 1080, 75 Hz** over HDMI. It already has audio in this setup. The Apple option would add a built-in camera and mic array as well as improving the screen and replacing its speaker system. The comparison is with the **regular 2026 Studio Display**, not the XDR.

| Keep the V277 + Neo pair | Replace it with Apple Studio Display |
| --- | --- |
| **$129.98** at listed prices for camera and light. The Acer monitor stays with ChopPi, and the camera plugs directly into the Windows capture host. | **[From $1,599](https://www.apple.com/shop/buy-mac/studio-display)** before mounting hardware and any light. That's **$1,469.02 more** than the Neo pair, comparing the two purchases as listed. |
| 1080p60 camera, with an adjustable light. Place the camera near eye level, independently of where the Pi screen sits. Keep the V277's existing audio. | [27-inch 5120 × 2880 at 60 Hz](https://www.apple.com/studio-display/specs/), **12 MP Center Stage camera with Desk View**, three mics, and six speakers. The 12 MP spec is sensor resolution, not a promise of OBS capture at 1080p60. No dedicated soft face light is included. |
| HDMI from the Pi still works exactly as before. The webcam doesn't change display routing. | One upstream Thunderbolt host connection and **no HDMI input**. Best used as a screen and camera for a supported Mac. Plugging the Mac in does not deliver the built-in webcam to OBS on the Acer. |
| Keeps the familiar dashboard and doesn't change the center stack. | If it earns a place as a Mac editing screen, order the **100 × 100 mm VESA** version for an arm. The panel with that mount is **11.9 lb**; rate the arm, desk or wall support for the weight and reach, and check where the top-edge camera lands. |

**Why the cable matters:** [Raspberry Pi 5 outputs display video over micro-HDMI](https://www.raspberrypi.com/products/raspberry-pi-5/); its USB-C connection is for power. Its advertised HDMI display output is up to 4K60. The Studio Display takes its host signal over Thunderbolt, so a normal HDMI cable or a simple USB-C adapter isn't a drop-in path to this display's 5K picture and built-in peripherals. The Acer laptop is a different case: a Thunderbolt connection is worth testing if this display is already available, but Apple's compatibility list doesn't include Windows PCs. Don't assume 5K, camera, mic, speakers, or Center Stage all work as needed on this Acer without testing them on the exact setup.

**What I'd buy for this job:** The $130 camera-and-light pair. Moving a webcam closer to eye level and softening the light helps a small facecam more than replacing the Pi's monitor. The Studio Display could make sense later as a **Mac-owned 5K editing screen**, with ChopPi kept on the V277 or its dashboard shown on the Mac separately if we build that feature. The screen has to earn its spot for editing and daily work. It doesn't solve the Acer's facecam job on its own.

## When the camera leaves the car

*December 12, 2026. Future experiment, not a working feature. Single-player games and simulator test maps only.*

I want the co-driver to learn a quiet street from the ordinary third-person view first. Then I want to try the version that makes me want to watch the replay: the camera cuts to the other side of the street, the car goes past, and the co-driver still knows where it is. No built-in Auto Drive. On Xbox, the only live inputs to the co-driver are ordinary captured game pixels, and the only outputs are ordinary controller inputs.

### Three questions, not one

- **Where is the camera?** Visual SLAM estimates camera motion while building or reusing a map of recognizable points. Match things that stay put, like building corners and curb markings. Treat moving traffic, the player car, reflections, and HUD graphics as separate layers instead of pinning them to the map. [ORB-SLAM3](https://arxiv.org/abs/2007.11898) is a baseline for mapping and relocalization; [DynaSLAM](https://arxiv.org/abs/1806.05620) is a useful reference for rejecting moving features. Neither paper establishes that this works in GTA.
- **Where is the car?** With a steady chase camera, the relationship between camera and car is constrained, though it can still shift with camera settings and movement. A cinematic camera can be parked at the curb while the car moves, or cut to a new angle entirely. A good camera pose then tells us nothing on its own about the car pose. Track the vehicle separately, estimate which direction it's pointing, and use the visible road as a constraint. If the car is hidden or its heading is ambiguous, mark its position uncertain instead of assuming the camera stayed attached to it.
- **Where should it go?** A SLAM map is not a route. Start with a road I chose and drove manually, with an ordered set of landmarks and turns. Match progress along that route, then find the drivable corridor and look ahead for the next turn. Compare runs with the on-screen waypoint or minimap available and hidden, if the view exposes one. That makes it clear how much navigation came from the road itself and how much came from visible game UI. Mapping static landmarks is also separate from deciding whether there is room to proceed around moving traffic.

For the lab notebook, the basic observation equation is **s p = K [R | t] P**: a 3D landmark P projects to an image point p using the camera's lens model K and pose R, t, with a homogeneous scale s. SLAM looks for poses and points whose projections agree with the observed pixels. A single camera alone does not give absolute distance scale. In BeamNG, recorded simulator truth can calibrate or score that estimate, but the visual-only test cannot read it while driving. For a known route, an offline map or known-size landmark could provide a scale reference; otherwise report error in route-relative units instead of claiming meters.

### The progression I'd actually build

| Pass | Test |
| --- | --- |
| **BeamNG ground truth** | Keep the straight-line braking exercise. Record the same empty loop manually in chase view and selected external camera views, with game truth in a separate evaluation log. Include stationary roadside shots, zoom changes, deliberate cuts, and an occluded car. |
| **BeamNG chase view, pixels only** | Run on recorded frames first, then in shadow mode, logging predicted steering and braking without sending inputs. Next try a slow closed loop, compare drift, missed turns and stops against the manual or simulator reference, and verify the physical override. |
| **GTA V, then GTA VI** | Establish a separate regular third-person baseline on one quiet, known Story Mode route in each game. No built-in Auto Drive, no game memory, no telemetry, no mods, no cloud inference. Don't assume a successful closed loop in BeamNG validates a different camera or game. |
| **Cinematic mode, optional** | Replay the same route from cinematic angles in shadow mode. Start with the segments where the vehicle and road both stay visible. On a cut, discard motion tracking across the cut, relocalize against recognizable landmarks, and reacquire the car and its heading before trusting the new view. Score continuity and handoff on both successful and failed cuts. |

The critical behavior is the handoff. When the capture freezes, the camera cuts, or confidence falls below the tested threshold, the co-driver must stop issuing stale steering or throttle. The independent controller watchdog neutralizes automated inputs and the manual override wins. Neutral is not a brake: I stay at the controls. Require several consistent frames and deliberate re-arming after a loss of control authority; don't silently resume on the first familiar-looking street corner. There will be beautiful camera angles that simply don't show enough road to use. Those can remain beautiful camera angles.

### How fast is fast enough?

Measure **photon-to-action as a chain**, rather than calling the model's inference time the loop time: game frame and capture delay, transfer and queueing, visual estimate, decision, controller output, and the first measurable in-game response. At 60 fps a new frame arrives about every **16.7 ms**. A controller can send updates more often, but it doesn't learn anything new by reading the same picture twice. Use fresh frames over a growing queue. Keep map updates and loop closure off the time-critical controller path, and make the watchdog independent of both.

A first **proposal**, not a claim: run capture at 60 fps if the selected mode supports it, aim for fresh visual estimates at **20–30 Hz**, and budget **under 100 ms at the 95th percentile from frame arrival on the Acer to controller output** on the empty test route. Measure full capture-to-visible-response timing separately; the 100 ms processing target does not include the console's render and response time. Log misses, age of the frame used, tracking loss, time to regain confidence, and override delay. Set the stale-frame cutoff from tests on the chosen route and confirm it still works when OBS is recording. The benchmark that matters is one clean stop and a clean handoff even in the slow runs.

[Tesla's Full Self-Driving (Supervised)](https://www.tesla.com/support/fsd) is inspiration for responsive behavior, not a stopwatch reference. A short, known virtual route is much more bounded, but an external HDMI player also starts with far less information than a real vehicle's built-in sensors. I wouldn't claim we're faster or better without comparable measurements. I'd rather show the same slow loop twice: first with the camera behind the car, then with a cinematic cut where the co-driver visibly knows when to keep going and when to hand the controls back.


## The final exam: a game it has never driven

*The long-term ambition is a local, supervised co-driver for virtual worlds where driving is part of the game. Tesla is the analogy for a smooth, responsive experience, not the benchmark for a real vehicle. BeamNG, GTA V and GTA VI are the development ladder. Forza Horizon is a test of whether the co-driver learned anything it can take with it.*

Choose the exact Forza title, a legal solo driving mode, and a handful of short routes **after freezing the build**. Before the first scored run, freeze the vision model, controller, thresholds, route-reading rules, and success criteria. No Forza footage for project training, no built-in driving assist doing the steering, no custom HUD reader, no game-specific calibration or practice. Ordinary platform controls (the same labeled stick and triggers) are fine. If a pretrained model is used, its original training data may be unknown; call this **held out from our development and tuning**, not proof that the model has never seen a Forza image anywhere.

Give it a destination via the same rule we'd use in other games, such as an operator-set waypoint visible on screen, or a simple instruction like “follow this road until the next safe stop.” A new map built from pixels **during** the run is allowed: that's the ability we're testing. A prebuilt Forza map, fresh fine-tuning, or a hand-written adapter belongs in a separate **adapted** run, never in the first result.

Begin with the regular third-person view. Use daylight, a low speed cap and a quiet short route, then vary roads, weather or traffic one at a time. Make cinematic cuts a separate stress test only where that title offers suitable views. Log the first attempts, including the ugly ones:

| Measure | What it tells us |
| --- | --- |
| Route completion and wrong turns | Did it reach the requested place, or just keep moving? |
| Contact, off-road time and stop error | Did its steering and braking still make sense in a game with different handling? |
| Manual overrides and cautious handoffs | Did it know when to stop issuing inputs? A timely handoff is good behavior, but does not count as a completed route. |
| Frame age and 95th-percentile response time | Did the loop stay responsive when the picture got unfamiliar? |

I'd set and publish pass criteria on the development games before seeing the held-out routes, and report the number of completed runs, contacts, interventions and failures side by side. A successful Forza test would show useful transfer to **one more game**, not that every virtual world is solved. If it recognizes the road but brakes badly, we have learned something more valuable than a victory clip: the perception transferred, but the control response did not. The longer-term win is a co-driver that can find its feet somewhere new and hand me the controls when it can't.


## The co-driver's two kinds of intelligence

*Long-range research direction. Begin these measurements as soon as the first BeamNG run is repeatable. Expand to more worlds only after the earlier gates are met. No production or road-use claim.*

A fast lap is one kind of competence. Pulling an articulated truck into a tight bay without clipping a curb, or getting a loaded rig unstuck without digging it deeper, is another. I want to see which decisions survive a change of game, camera, and vehicle, and which ones have to be learned again.

| Private test ladder | What the test actually rewards |
| --- | --- |
| **BeamNG, GTA V and GTA VI** | Separate seeing from driving. Prove slow starts, repeatable stops, route following and clean handoff in BeamNG first. Carry those checks through each Story Mode or authorized simulator test before attempting cinematic views. |
| **Forza Horizon, held out first** | Freeze the model and rules before the first scored run, as described above. Use it to test transfer to unfamiliar roads and handling, not to chase a leaderboard time. If we later adapt on Forza, preserve the original result and hold out another game or set of scenarios. |
| **Euro Truck Simulator 2** | Plan an approach to a loading bay, allow room for trailer swing, reverse through a turn, and stop at a precise mark. Track clearance errors and docking attempts, not speed. |
| **MudRunner and SnowRunner** | Pick a line through low grip and uneven ground, account for load and slope, and recognize when to stop, back out or rethink a route. Score recovery, cargo loss and unnecessary wheelspin, not just arrival time. |

These are candidates, not a permission list. Separate data used to learn from runs used to grade the result. Keep all training and testing private, with no multiplayer, competitive progression, or leaderboard automation. Publish only eligible gameplay clips and engineering findings, not datasets, game assets, weights or automation tools.

### Navigation decides where; motion decides how

**Navigation intelligence** takes a goal plus what the system knows about its position, road connections and uncertainty. Its output should be something I can read back: *the next useful waypoint is the second opening on the left; the first is blocked; I'm not yet sure this is the right street.* Measure wrong turns, progress, and whether it changes its mind when the evidence changes.

**Control and motion intelligence** takes the intended path and the current vehicle state. It decides how to follow that path or stop: *I'm closing too fast, I have less grip than before, and the same pedal input won't stop me at the same place.* Score stop error, jerk, clearance and handoff time. The model need not be an LLM. Start with an inspectable controller and compare it with any learned policy. Give navigation a way to say *unknown*, rather than converting a guess straight into steering.

### What actually made it brake?

Start with matched simulator scenes. Show a wall across the path, then move the same wall off to the side with the car at the same speed. Test the same path with and without an obstacle, and test identical apparent distance at different closing speeds. For navigation, keep the street the same and change only the goal waypoint, or block one branch without changing the destination. These comparisons help tell a road cue from a coincidence such as a shadow.

If the system exposes named signals, log them first: estimated closing speed, obstacle overlap with the planned path, confidence, requested deceleration, and final brake output. In **offline replay**, change one named input at a time or swap its value between two matched runs while holding the rest fixed. Does the brake request change as expected? Does it stay unchanged when an irrelevant feature changes? Repeat across views, vehicles and unfamiliar roads, and report failed explanations. A logged correlation is a clue; a controlled intervention gives stronger evidence that a signal actually mattered.

For a learned model, the useful clue is usually a pattern of **activations during that run**, not a single magic weight. Weights are the stored parameters; activations are the signals flowing through them for a given scene. In an offline copy, compare matched activations, temporarily mask a candidate feature, or substitute a matched activation from the counterpart run. Include sham interventions and matched controls; patches can create unnatural states, and results depend on the test setup. [Activation-patching methodology](https://proceedings.iclr.cc/paper_files/paper/2024/hash/06a52a54c8ee03cd86771136bc91eb1f-Abstract-Conference.html) is a starting reference, not proof that an LLM method transfers unchanged to driving.

**The engineering choice I'd make:** use those interventions to understand the model. For intentional braking inside the simulator, use an explicit, testable stop request or human override outside the learned model. Never make a critical stop depend on reproducing a hidden activation. Keep a record of what it saw, what it asked for, what the separate controller did, and which authority had control. That's the part I'd want to be able to explain frame by frame.

### Publication and permissions are separate gates

A gameplay video policy answers *what can I post?* It does not necessarily answer *can I use game material for model development, or automate inputs in this mode?* Keeping it private does not change that distinction. Before any title enters the training or active-control ladder, check the exact edition, platform, mode and intended use. Where written terms do not clearly cover the experiment, use self-authored simulator scenes instead, or seek written scope from the rights holder before proceeding. No permissions are claimed here.

- [SCS's content-sharing license](https://eurotrucksimulator2.com/ets2_content_sharing_licence.pdf) covers eligible footage captured by owners of a lawful copy, subject to its terms. [Focus's console creative-content rules](https://www.focus-entmt.com/en/eula/consoles) allow qualifying commentary and impose attribution and other limits. Recheck the actual MudRunner or SnowRunner platform license; neither policy settles private training or automated play by itself.
- [Forza's code of conduct](https://support.forza.net/hc/en-us/articles/360035563914-Forza-Code-of-Conduct) and [Xbox content rules](https://www.xbox.com/en-US/developers/rules) are separate checks. Do not use competitive, connected-reward, or public modes for automation. Hold the Forza input test if the terms do not clearly allow the exact offline setup; don't infer permission from the fact that inputs look like a controller.
- [Rockstar's footage policy](https://support.rockstargames.com/articles/7bNaeoMFTV0iUDGhStTXvz/policy-on-posting-copyrighted-rockstar-games-material) is conditional. [Take-Two's terms, section 2.3](https://www.take2games.com/legal/en-US/) explicitly restrict using its content to develop or train tools covered by its definition of generative AI. Do not assume a controller-only experiment is approved or that this clause covers every classifier the same way. Keep Rockstar content out of training unless the exact use is cleared. For any published clip, clear or mute licensed soundtrack material, credit the game, avoid standalone cinematics where prohibited, and check separate terms for monetization or studio promotion.

### A driver aid should make it easier to stop

The public-transport idea is a separate research program, not the next port of the game controller. I'd start with **non-actuating support** in a depot simulator: help a driver anticipate a difficult maneuver or plan a safe break, show uncertainty, and measure whether the alert reduces workload or just adds another thing to think about. A late-night city bus and a long-distance coach have different conditions and operating rules. Work with drivers, operators, safety specialists and labor representatives on when a warning helps and what should never be inferred about an individual from a noisy signal.

The aviation idea sometimes called *get-there-itis* is the pressure to finish because the destination is close. An aid should make it easier to stop and get relief, not reassure a fatigued driver that they can stretch the last ten minutes. Where it applies, [49 CFR 392.3](https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-392/subpart-A/section-392.3) bars unsafe commercial operation due to fatigue. An alert doesn't replace rest, operating rules, or the driver's judgment.

No public-road or passenger testing based on game performance. Any move toward vehicle control would require an authorized partner, a separately engineered safety system, a defined operating envelope, independent verification and a formal safety case, plus applicable regulatory review. Human authority, independent safety functions, false alarms and failure behavior all need evidence, not a demo. [NHTSA's automation overview](https://www.nhtsa.gov/vehicle-safety/automated-vehicle-safety) and [California DMV's testing and deployment program](https://www.dmv.ca.gov/portal/vehicle-industry-services/autonomous-vehicles/) distinguish assistance from automated driving and show why the applicable pathway depends on the function and vehicle. Aviation stays outside this roadmap; it would need its own review and certification.

The part worth carrying out of the game is the habit of proving what made a decision, knowing when the answer is uncertain, and leaving the human a clear way to say stop.
