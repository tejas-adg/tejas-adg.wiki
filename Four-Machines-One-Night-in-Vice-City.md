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
| **Mac Studio, M5 Ultra** | The dream permanent Mac: capture and production, editing, Apple development, and an option for local inference after a like-for-like test. The [max configuration](https://www.apple.com/mac-studio/specs/) is 36 CPU cores, 80 GPU cores, 32 Neural Engine cores, 512 GB unified memory, and a 16 TB SSD. That's the dream specification, not a requirement for one good stream. |
| **ORIGIN PC Arachnid** | The permanent Windows counterpart to the Studio: BeamNG, CUDA work, Windows-native tooling, and heavy renders. [ORIGIN’s Arachnid](https://www.originpc.com/configurator/arachnid/) is a full-tower custom system, not a fixed parts list. The CPU, GPU, cooling, and storage can wait until there's a build date and a workload to size them for. |

I'd give the tower a vented spot at the right end of the furniture and keep the Mac low on the work surface, out of the main sightline. The Xbox gets its own clear spot; the Acer gets a parking place, not a permanent tether. ChopPi is still there, doing its own little thing. It isn't the broadcast computer and it doesn't have to stay online for the Xbox to be playable.

## The view from the chair

**Center, low:** the existing [Alienware AW3225QF](https://www.dell.com/en-us/shop/alienware-32-4k-qd-oled-gaming-monitor-aw3225qf/apd/210-blmq/), the 32-inch-class 4K QD-OLED, stays the main screen. It's where the road and primary work should be, straight ahead with no need to look up.

**Center, above:** the current ChopPi monitor. Its own menu shows **HDMI, 1920 × 1080, and 75 Hz** at the time of the photo. That's the signal it reported, not a verified maximum refresh rate or model ID. The field called “Series Number” is not enough to identify the model; I’m leaving the identifier and its photo out of the public page. Check the rear model label or the monitor's electronic ID before choosing an upper mount.

**Left and right:** two exact [55-inch Samsung Odyssey Ark 2nd Gen displays](https://www.samsung.com/us/monitors/gaming/55-inch-odyssey-ark-2nd-gen-4k-uhd-165hz-1ms-quantum-mini-led-curved-gaming-screen-sku-ls55cg970nnxgo/), **LS55CG970NNXGO**, both upright in [Cockpit Mode](https://www.samsung.com/us/support/answer/ANS10006958/). Rotate the curved screen, and what used to wrap around you horizontally now rolls over you from above. The panel isn't literally flat at the bottom. I'd put the most useful content down low: a reference and timeline on the left, audio meters and the stream preview on the right. The upper portions can be slow-moving scenery or tall dashboards rather than windows I have to read all evening.

**Left return wall:** the [43-inch Samsung The Frame](https://www.samsung.com/us/lifestyle-tvs/the-frame/43-inch-the-frame-qled-4k-tv-ls03fa-sku-qn43ls03fafxza/) stays in landscape as the Vice City showcase. It rotates through the screenshot collection in Art Mode instead of extending the desktop. That's the first wall I'd want to see when I walk in, even when everything at the desk is off.

This is closer to a small control room than a monitor arm project. Samsung's [model spec sheet](https://images.samsung.com/is/content/samsung/p6pim/us/ls55cg970nnxgo/specsheet/us-specsheet-ls55cg970nnxgo-550329968.pdf) gives **91.5 lb / 41.5 kg per Ark on its stand**. That's **183 lb before anything else**. The bare upright screens and the Alienware alone sketch out roughly seven feet of frontage before gaps, stands, and rotation clearance. That's a first paper estimate, not a fit claim. Mock up the panel outlines on the wall, check the seat height and tilt envelope, and measure how the left Ark approaches the showcase wall. Size the furniture for the concentrated loads, leave room for both One Connect boxes and cable bends, and verify all mount ratings independently. Don't put an Ark on a normal monitor arm.

## The show leaves from the cloud

Here's the correction to the earlier [brake pedal plan](https://github.com/tejas-adg/tejas-adg/wiki/The-Last-Inch-of-the-Brake-Pedal): the finished program does **not** come back from AWS to my desk to be streamed again.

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
