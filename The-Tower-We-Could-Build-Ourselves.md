> A parts-first alternative to the ORIGIN Arachnid in [Four Machines, One Night in Vice City](Four-Machines-One-Night-in-Vice-City). US prices checked December 12, 2026. Nothing ordered.

I want the tower to outlast the first build that goes into it. The black 9000D is the piece I'd carry forward: it has removable radiator trays, room to route the big cables without wrestling them, and a place for a little second computer someday. For now, it's one Windows machine with a Core Ultra 9, one liquid-cooled RTX 5090, and 64 GB of memory. I want to see what it costs to build that version myself.

**[Open the Newegg Build List](https://newegg.io/6c2a350)** · **[Black 9000D at Corsair](https://www.corsair.com/us/en/p/pc-cases/cc-9011273-ww/9000d-rgb-airflow-super-full-tower-pc-case-cc-9011273-ww)**

## The parts and the receipt

| Part | Exact choice | Observed price |
| --- | --- | ---: |
| CPU | [Intel Core Ultra 9 285K](https://www.newegg.com/p/N82E16819118505), 24 cores, LGA1851 | $629.99 |
| Motherboard | [ASUS ROG Maximus Z890 Hero](https://www.newegg.com/p/N82E16813119691), ATX | $496.26 |
| Memory | [Corsair Vengeance RGB 64 GB](https://www.newegg.com/p/N82E16820982340), 2 × 32 GB DDR5-5600 CL40 (CMH64GX5M2D5600C40) | $1,039.99 |
| GPU | [MSI RTX 5090 32G SUPRIM LIQUID SOC](https://www.newegg.com/p/N82E16814137916), 32 GB, factory-sealed 360 mm liquid cooler | $7,199.99 |
| PSU | [Seasonic PRIME TX-1600](https://www.newegg.com/p/N82E16817151262), SSR-1600TR2 listing marked ATX 3.1 / PCIe 5.1 | $559.99 |
| Boot and scratch | [Samsung 9100 PRO 2 TB](https://www.newegg.com/p/N82E16820147903), bare Gen 5 NVMe | $379.99 |
| Projects and captures | [Samsung 990 PRO 4 TB](https://www.newegg.com/p/N82E16820147879), bare Gen 4 NVMe | $699.99 |
| OS | [Windows 11 Pro retail USB](https://www.newegg.com/p/N82E16832351749) | $198.99 |
| | Newegg Builder's displayed combo discounts | −$30.00 |
| | **Eight-part Newegg subtotal** | **$11,175.19** |
| Case | [Corsair 9000D RGB AIRFLOW, black](https://www.corsair.com/us/en/p/pc-cases/cc-9011273-ww/9000d-rgb-airflow-super-full-tower-pc-case-cc-9011273-ww), CC-9011273-WW, Corsair direct; [Newegg](https://www.newegg.com/p/N82E16811139232) was out of stock | $519.99 |
| CPU cooler | [ARCTIC Liquid Freezer III Pro 360 A-RGB, black](https://www.newegg.com/p/2YM-004H-00079), ACFRE00184A, separate Newegg marketplace listing not selectable in the Builder | $169.98 |
| | **DIY tower estimate before tax and shipping** | **$11,865.16** |

Corsair's product link is the shareable route to the exact case. A browser cart isn't a public parts list. I keep account-only cart details off this page. The DIY prices are a snapshot, not a checkout quote; combo discounts, seller, stock, and shipping can change. With no combo discounts, the estimate is **$11,895.16**. Extra case fans, optional loop parts, monitors, and capture equipment aren't included.

### What did building it myself save?

The earlier [ORIGIN Arachnid configuration](https://www.originpc.com/configurator/arachnid/) was **$11,508**, or **$11,707.99** with the separate Windows 11 Pro license budget. This DIY list is **$157.17 more** after the displayed Newegg discounts, even with the MSI card costing $300 less than the Gigabyte liquid model I first priced.

Keeping every other price fixed, the MSI card would have to drop to **$7,042.82** just to tie that ORIGIN price. A cheaper air-cooled card could change the math, but that would answer a different question. I'm comparing liquid 5090 builds. ORIGIN includes the work of putting it together and a system-level support contact; DIY lets me carry my chosen chassis and power supply into later builds, with each part's own warranty. At these prices I'd keep the DIY list as a plan, not rush to buy it.

## What stays when the silicon changes

- **Case:** Corsair calls this one the **9000D RGB AIRFLOW**. The [manual](https://www.corsair.com/us/en/explorer/diy-builder/cases/corsair-9000d-rgb-airflow/) shows primary ATX/E-ATX support and an optional **Mini-ITX** second board above the PSU shroud, with a separate SFX/SFX-L power supply position. It does not take two full-size boards. Its adjustable trays support large radiators, including paired 480 mm configurations in supported positions. It includes an iCUE LINK hub, not a full set of fans. No second system is budgeted. [TechPowerUp's hands-on case review](https://www.techpowerup.com/review/corsair-9000d-rgb-airflow/) is useful for seeing how the trays and interior actually go together.
- **Power supply:** [Seasonic's ATX 3.1 PRIME TX spec](https://seasonic.com/atx3-prime-tx/) lists Titanium efficiency, a native 12V-2×6 cable on the ATX 3.1 version, and a **12-year warranty**. Verify the revision on the box, not just the overlapping PRIME TX product name. There is already ample headroom for one 5090 below 1,600 W; the rating is a ceiling, not a constant draw. Don't plan around pulling full rated power alongside other gear on a shared outlet, or reuse another modular PSU's cables.
- **Memory and storage:** Two 32 GB sticks in A2/B2 leave the other slots free. The 5600 CL40 kit is the selectable price anchor, not the fastest kit I'd put on my eventual order. I'd recheck a validated **64 GB DDR5-6400 CL32 Intel XMP** kit, such as [this Corsair listing](https://www.newegg.com/p/N82E16820236959), instead of paying over $1,000 for slower RAM. Verify the exact kit against the motherboard list and test XMP stability. Use the motherboard heatsinks, with the 9100 PRO in **M.2_1** and the 990 PRO in **M.2_2** or another non-sharing Gen 4 slot. [ASUS's lane map](https://rog.asus.com/motherboards/rog-maximus/rog-maximus-z890-hero/spec/) lists **M.2_3 and M.2_4** as sharing lanes with the main GPU slot.

## Cooling: two sealed loops first

My CPU pick is **ARCTIC Liquid Freezer III Pro 360**. [Tom's Hardware tested this Pro family on Intel and AMD](https://www.tomshardware.com/pc-components/liquid-cooling/arctic-liquid-freezer-iii-pro-review/2) and measured strong cooling; [PC Gamer's A-RGB test](https://www.pcgamer.com/hardware/cooling/arctic-liquid-freezer-iii-pro-360-argb-review/) adds a useful look at the exact fan-equipped variant. Fast fans can get loud, so I'd tune for the sound I'd want near a microphone, then measure temperatures. The [ARCTIC manual](https://support.arctic.de/liquid-freezer-iii-pro-360) covers LGA1851 mounting. Check its pump and the top M.2 cover against the exact board, and dry-fit the 38 mm radiator plus its fans before committing to a mounting position.

I'd start by dry-fitting the [MSI card's 360 mm radiator](https://www.msi.com/Graphics-Card/GeForce-RTX-5090-32G-SUPRIM-LIQUID-SOC/Specification) as front intake and the CPU radiator as roof exhaust. Both radiator high points should sit above their pumps; check tube reach, connector bend clearance, and RAM/VRM clearance with both assemblies installed. The radiator fans give the first build an intake and exhaust path. Leave spare mounts empty until temperatures or acoustics show where another fan would help. These are two separate sealed coolers, so either assembly can be replaced without draining the other.

If the plumbing becomes part of the fun later, [Corsair Hydro X](https://help.corsair.com/hc/en-us/sections/360004037552-Custom-Liquid-Cooling-Hydro-X-Series) is where I'd start: documented parts and a configurator make a first open loop easier to plan around this case. EK is still a candidate for a specific block, but [EK announced that LM TEK took over brand operations](https://www.ekwb.com/news/ek-brand-transition-lm-tek-d-o-o-the-home-of-ek-brand-takes-over-operations/). I'd check who services the exact SKU and whether compatible spares are available rather than buying based on the old reputation. There is no useful blanket winner across every pump, block, and radiator. An open loop would be its own project, with its own drain, maintenance, and GPU-block compatibility checks. Don't cut into the sealed MSI cooler to get there.

The first version has a simpler job: get the Windows tower running, spend an evening in BeamNG, and see what the microphone hears when I finally lift off the brake.
