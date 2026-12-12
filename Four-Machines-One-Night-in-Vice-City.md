# Four Machines, One Night in Vice City

*December 12, 2026 · Diary After Dark · A room I haven't built yet*

I don't want to upgrade my way out of the Xbox that started this. To me, the Xbox 360 is a little monument to the start of GTA V. The Series X is my monument to the start of GTA VI. Other people have their PlayStation memories; this one is mine. Even if I put two absurdly powerful computers on either side of it one day, the little black tower with the pink palm tree is the one I'd point to when somebody asks where the whole thing began.

![Concept illustration: a landscape Frame on the left wall, two tall portrait Arks flanking a lower Alienware and upper ChopPi display, with the four machines around the desk.](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/vice-city-dream-desk.png)

*Concept illustration, not a measured floor plan. The Frame lives on the left return wall; it is not the fifth monitor in the desk row.*

## Four machines, four jobs

| Machine | What it does in this room |
| --- | --- |
| **Xbox Series X** | The place I actually play Vice City. It stays close enough to reach, in the open with ventilation, not hidden in a cabinet. Its HDMI goes to a compatible capture-and-passthrough path, and the normal controller is always ready. |
| **Acer Predator Helios Neo 16S AI** | The portable workbench that can come with me. It's also the first BeamNG and local vision test machine, because it already exists and works. Later it can dock here without being permanently tied to the broadcast. |
| **Mac Studio, M5 Ultra** | The dream permanent Mac: editing, Apple development and production. The Acer starts as the capture host; inference on the Mac would be a separate like-for-like test. The [max configuration](https://www.apple.com/mac-studio/specs/) is 36 CPU cores, 80 GPU cores, 32 Neural Engine cores, 512 GB unified memory, and a 16 TB SSD. That's the dream specification, not a requirement for one good stream. |
| **ORIGIN PC Arachnid** | The permanent Windows counterpart to the Studio: BeamNG, CUDA work, Windows-native tooling, and heavy renders. [ORIGIN’s Arachnid](https://www.originpc.com/configurator/arachnid/) is a full-tower custom system, not a fixed parts list. The CPU, GPU, cooling, and storage can wait until there's a build date and a workload to size them for. |

I'd give the tower a vented spot at the right end of the furniture and keep the Mac low on the work surface, out of the main sightline. The Xbox gets its own clear spot; the Acer gets a parking place, not a permanent tether. ChopPi is still there, doing its own little thing. It isn't the broadcast computer and it doesn't have to stay online for the Xbox to be playable.

## The view from the chair

**Center, low:** the existing [Alienware AW3225QF](https://www.dell.com/en-us/shop/alienware-32-4k-qd-oled-gaming-monitor-aw3225qf/apd/210-blmq/), the 32-inch-class 4K QD-OLED, stays the main screen. It's where the road and primary work should be, straight ahead with no need to look up.

**Center, above:** the existing **Acer V277**, connected to ChopPi over HDMI. The display identifies as V277 over HDMI and its menu showed **1920 x 1080 at 75 Hz**. That is the observed mode, not a verified maximum; the full retail suffix is still unconfirmed. The serial and photo stay off this page.

**Left and right:** two exact [55-inch Samsung Odyssey Ark 2nd Gen displays](https://www.samsung.com/us/monitors/gaming/55-inch-odyssey-ark-2nd-gen-4k-uhd-165hz-1ms-quantum-mini-led-curved-gaming-screen-sku-ls55cg970nnxgo/), **LS55CG970NNXGO**, both upright in [Cockpit Mode](https://www.samsung.com/us/support/answer/ANS10006958/). Rotate the curved screen, and what used to wrap around you horizontally now rolls over you from above. The panel isn't literally flat at the bottom. I'd put the most useful content down low: a reference and timeline on the left, audio meters and the stream preview on the right. The upper portions can be slow-moving scenery or tall dashboards rather than windows I have to read all evening.

**Left return wall:** the [43-inch Samsung The Frame](https://www.samsung.com/us/lifestyle-tvs/the-frame/43-inch-the-frame-qled-4k-tv-ls03fa-sku-qn43ls03fafxza/) stays in landscape as the Vice City showcase. It rotates through the screenshot collection in Art Mode instead of extending the desktop. That's the first wall I'd want to see when I walk in, even when everything at the desk is off.

This is closer to a small control room than a monitor arm project. Samsung's [model spec sheet](https://images.samsung.com/is/content/samsung/p6pim/us/ls55cg970nnxgo/specsheet/us-specsheet-ls55cg970nnxgo-550329968.pdf) gives **91.5 lb / 41.5 kg per Ark on its stand**. That's **183 lb before anything else**. The bare upright screens and the Alienware alone sketch out roughly seven feet of frontage before gaps, stands, and rotation clearance. That's a first paper estimate, not a fit claim. Mock up the panel outlines on the wall, check the seat height and tilt envelope, and measure how the left Ark approaches the showcase wall. Size the furniture for the concentrated loads, leave room for both One Connect boxes and cable bends, and verify all mount ratings independently. Don't put an Ark on a normal monitor arm.

## The show leaves from the cloud

The finished program goes directly from AWS to both destinations. The [co-driver research](The-Last-Inch-of-the-Brake-Pedal) runs on a separate local path.

```text
LOCAL                       AWS                               LIVE
Xbox + capture         ──▶  Compose and encode program    ──▶  YouTube ingest
Mic + clean program         + approved alerts and titles  └─▶  Twitch ingest
                            + per-destination graphics

HDMI observation ──▶ local co-driver ──▶ controller   (separate lane)
```

The desk sends one clean video-and-audio contribution and can keep a local clean recording. AWS processes approved chat events and Super Chats, renders the violet-and-gold graphics there, and sends the finished streams directly to each platform's ingest endpoint. A return confidence preview is useful, but it isn't part of the delivery path and must not feed the local mix back into itself.

A managed candidate is [AWS Elemental MediaLive motion graphics](https://docs.aws.amazon.com/medialive/latest/ug/feature-mgi.html) with an HTML5 overlay and [separate RTMP outputs](https://docs.aws.amazon.com/medialive/latest/ug/creating-rtmp-output-group.html). First prove that each destination can get the intended graphics. If a single channel can't give us independent per-platform compositing, test separate cloud composition paths rather than assuming two output URLs are two different pictures. Don't put YouTube chat or YouTube Super Chats into the Twitch feed. Keep any combined view private to me, recheck [Twitch's simulcasting rules](https://help.twitch.tv/s/article/simulcasting-guidelines?language=en_US) at launch, and test with synthetic alerts before any public broadcast. Benchmark uplink stability, audio sync, reconnects, and cloud cost before choosing a production stack.

The local driver gets no chat or cloud commands. If the sparkle service drops, the wheels still answer to my controller, and the desk can keep recording. Nothing here needs to be ordered or deployed to prove the first clean stop in BeamNG.

I'd build this room in layers. First the Xbox and the screens I already have. Then the capture path and a private rehearsal. The two Arks, the tower, the Studio, the whole wall of Vice City. That's the long version. The little black tower with the palm tree already started the story.

## The revised cart: top chips, sensible capacity

*December 12, 2026 · U.S. pricing snapshot, not an order*

The fully loaded Mac above was the thought experiment. For the actual wishlist, keep the **top M5 Ultra (36-core CPU, 80-core GPU)**, but take the included **96 GB unified memory and 1 TB SSD**. [Apple's matching configuration](https://www.apple.com/shop/buy-mac/mac-studio/m5-ultra-chip-36-core-cpu-80-core-gpu-96gb-memory-1tb-storage) comes to **$6,799**, down **$23,000** from the 512 GB / 16 TB version. No change to the chip.

On the Windows side, keep the [Arachnid](https://www.originpc.com/configurator/arachnid/) with a Core Ultra 9 285K, liquid-cooled RTX 5090 32 GB, **64 GB DDR5-5600**, 2 TB fast boot SSD, 4 TB project SSD, and Corsair HX1200i 1,200 W Platinum. The builder showed **$11,508** on promotion. Its Windows 11 Pro option was unavailable in that configuration, so include **$199.99** for a [separate Pro license](https://www.microsoft.com/en-us/d/windows-11-pro/dg7gmgf0d8h4).

| New item | Budget |
| --- | ---: |
| Mac Studio, top M5 Ultra, 96 GB / 1 TB | $6,799.00 |
| Arachnid as configured | $11,508.00 |
| Windows 11 Pro license allowance | $199.99 |
| [Two 55-inch Odyssey Arks](https://www.samsung.com/us/monitors/gaming/55-inch-odyssey-ark-2nd-gen-4k-uhd-165hz-1ms-quantum-mini-led-curved-gaming-screen-sku-ls55cg970nnxgo/) | $5,399.98 |
| [43-inch The Frame](https://www.samsung.com/us/lifestyle-tvs/the-frame/43-inch-the-frame-qled-4k-tv-ls03fa-sku-qn43ls03fafxza/) | $899.99 |
| [Elgato 4K X](https://www.elgato.com/us/en/p/game-capture-4k-x) | $249.99 |
| **Subtotal** | **$25,056.95** |

The Acer, Xbox, Alienware, and the **Acer V277** already here don't go on the bill. The V277 name was verified over HDMI; the exact retail suffix is still unconfirmed. Furniture, mounts, shipping, tax, the controller lab, and AWS usage aren't in this subtotal.

## The first stream, before the whole room

The room above is the long version. The first stream can happen with the Series X, Alienware and Acer already on hand. I want the first public clip to be one slow lap, one good stop, and a return to manual control without a cut. That is a demonstration goal, not a launch announcement. The experiments which decide whether the co-driver is ready live in [The Last Inch of the Brake Pedal](The-Last-Inch-of-the-Brake-Pedal).

February 15, 2027 was floated as a possible start for a slow GTA VI Story Mode playthrough, potentially spread across a year. If life is busy, it can wait until 2028. Neither is a promised date. Rehearse and record privately first; only publish authorized clips and findings. Check the [game-use and footage constraints](The-Last-Inch-of-the-Brake-Pedal#publication-and-permissions-are-separate-gates) for the title and platform, and clear or mute licensed music before sharing.

## The desk decisions, in order

*December 12, 2026. This appendix records the working streaming and buying choices; prices are snapshots in U.S. dollars, before tax and shipping. Nothing was ordered. The earlier maxed-out Mac spec is the starting thought experiment, not the current configuration.*

### 1. From the Arachnid to a parts-built tower

The sketch above started with an ORIGIN Arachnid and a fully optioned Mac Studio. The Series X, portable Acer, Alienware, and upper Acer V277 are already here. The two portrait Odyssey Ark displays and The Frame are part of the room plan, not required for the first stream.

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

## Earlier host shortlist and the capture rehearsal

**Use the Acer first.** It's already the Windows BeamNG machine. Its RTX 5070 Ti Laptop GPU can run the local vision experiments, and OBS can use [NVENC](https://obsproject.com/kb/hardware-encoding) for video encoding. Start with a modest capture feed for the driver, then measure median and worst-tail frame age, dropped frames, inference time, and OBS headroom during a private recording. Use the same test scene for comparisons. A capture card's USB feed, the passthrough to the monitor, and the game render are three different things with different limits. Verify the actual capture and passthrough combination rather than assuming the monitor must drop to the inference resolution.

**The dream desk: Mac Studio M5 Ultra.** Apple's [top U.S. configuration](https://www.apple.com/shop/buy-mac/mac-studio/m5-ultra-chip-36-core-cpu-80-core-gpu-512gb-memory-16tb-storage) is a 36-core CPU, 80-core GPU, 32-core Neural Engine, 512 GB unified memory, and 16 TB SSD. The [base Ultra](https://www.apple.com/mac-studio/specs/) starts at 30 CPU cores, 64 GPU cores, 96 GB unified memory, and a 1 TB SSD. The Ultra has dedicated media engines, and OBS supports Apple hardware encoding. It was considered as a dedicated Xbox capture, inference, editing, and streaming station while the Acer stayed the BeamNG test box. The later 4K X HDR check above makes the Windows Acer the starting capture host. It is not a native replacement for the Windows BeamNG setup, and CUDA code does not move to a Mac unchanged. I'd test the same capture device, model, color handling, controller handoff, and OBS scene using a Metal-compatible runtime or Core ML before migrating. It takes measurements, not 512 GB of memory, to justify buying the top one for this job.

Keep the FPGA optional and useful. On either desk, a host can handle local vision and planning while the FPGA handles deterministic output and the watchdog. A [Zybo Z7-20](https://github.com/Digilent/Zybo-Z7-20-HDMI) is appropriate for a separate HDMI crop/resize bench experiment. It's not the centerpiece of the production passthrough. No hardware has been qualified or bought.

## How AWS handles the graphics

The show has its own track: violet-and-gold chat cards, a little glow for a Super Chat, and the occasional dramatic title when nothing much is happening. That can all run separately from the driver.

**Planned:** Read eligible YouTube live events through the [official Live Chat API](https://developers.google.com/youtube/data/reference/rest/v3/liveChatMessages/streamList). Use a small AWS worker only while live (an ECS Fargate task is one candidate for the long-lived upstream connection). Normalize and deduplicate events, reject anything not approved for display, and push display-only messages over [API Gateway WebSocket](https://docs.aws.amazon.com/apigateway/latest/developerguide/websocket-api-chat-app.html). Serve the overlay artwork from S3 behind CloudFront. For the dream setup, the clean program goes up once, AWS composites and encodes it, and the cloud sends finished feeds straight to Twitch and YouTube. Local OBS compositing remains a rehearsal option, not the production return path. Keep authorization tokens server-side, escape chat as text, and make alerts dismissible. Start with synthetic events and a static fallback. Platform eligibility, API limits, logging, retention, and cost can get their own build note later.

There is no route from chat to the controller. If AWS or the chat feed goes down, the sparkles go dark; the driver and local recording don't care. If the streaming platform goes down too, the local recording can continue.

## Optional controller-bench shopping notes

These are alternatives for low-voltage bench work, not equipment required to start the first BeamNG study. The first run can use the existing Acer and software-only input. Bench equipment was not included in either tower or full-room total.

| Pick | Four-channel scope with its own display | Why I'd choose it |
| --- | --- | --- |
| **Desk: RIGOL DHO914S** | 125 MHz, 12-bit, up to 1.25 GSa/s and 50 Mpts, 7-inch touch display. Peak memory and sample rate are not per channel with everything enabled. Optional logic probe for digital capture; built-in generator on the S model. [RIGOL specs](https://www.rigolna.com/products/digital-oscilloscopes/dho900/dho914s/) · [channel limits](https://eu.rigol.com/eu/Images/DHO900_DataSheet_EN_tcm30-5747.pdf) | My first pick for the controller bench. The knobs and mixed-signal option make it easy to compare a DAC update with what the pad actually sees. |
| **Portable: Micsig STO1004, current Gen 6 revision** | 100 MHz, 12-bit, four analog channels, up to 1 GSa/s and 110 Mpts, 8-inch 1280×800 screen, built-in battery. [Micsig Gen 6 specs](https://www.micsig.com/index.php/STOxilieKUN/6.html) | The same useful measurement class in a battery tablet. Check the exact generation before buying; listings for the same model name don't all match the current spec sheet. |

The [TI DAC80508-04EVM](https://www.ti.com/tool/DAC80508-04EVM) stays on the shortlist, not the shopping cart. Its eight outputs can cover six axes *if* the measured signal ranges and loading are compatible. The design should hold the external outputs off through power-up, then apply calibrated neutral values before arming. On loss of a heartbeat, the controller interface must give up control independently of the model. A precision DAC doesn't make a stop feel better if the zero point is wrong.
