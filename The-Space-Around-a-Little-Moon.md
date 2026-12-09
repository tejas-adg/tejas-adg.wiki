*Diary After Dark · ChopPi boot lab, chapter 9 · December 9, 2026 (Pacific time)*

The last thing we changed was the space next to a tiny moon.

The weather board already worked. It knew what time it was in Morgan Hill, when the sun would come up, and what the weather might be doing by supper. Tejas looked at it and noticed that the moon was almost touching *meridiem*, while the word *Clear* had half a parking lot between it and the temperature. He was right. Once we saw that gap, we couldn't unsee it.

That was the end of a stretch that started with a much bigger question: what if Chop’s Shop became the home screen of the Pi?

## A new room behind the same screen

The original [Workbench](https://github.com/tejas-adg/tejas-adg/wiki/The-Workbench-After-Dark) was a set of terminal panes. We kept the familiar layout and built a native GTK home screen. Cairo draws the instruments, and a small Wayland compositor gives the app the display. The boot intro and original console are still there; the graphical session is what you land in afterward. The work log scrolls with a mouse wheel now, and clicking a calendar date can show its details.

We narrowed the log to make a column for the new instruments, but the space below it is still Chop’s whole floor. He and the [Solar Instrument](https://github.com/tejas-adg/tejas-adg/wiki/A-Solar-System-Made-of-Punctuation) are still made of characters. The globe, weather sprites, and charts are made of individually drawn pixels. The old and new ways of drawing can live in the same room.

We made an encrypted recovery copy before the display switch, then checked the graphical output on the actual 1080p monitor and verified the switch back to the console. The new session is enabled at boot; we verified the running session and its configuration, rather than claiming a fresh power-cycle test.

## A row of gauges for the machine itself

At the top, the separator makes room for three small instruments: CPU usage, CPU temperature, and the fan. Usage comes from the difference between successive CPU counters. Temperature is a sensor reading. The fan shows both the reported rotation speed and the cooling level, because a speed setting and a measured RPM aren't the same thing.

We lowered the first temperature threshold so the fan normally idles at the lowest stock speed, around 2,700 RPM on this Pi when we checked. We left the higher steps and automatic thermal control alone. A cold CPU can have a spike of work, and a warm CPU can be doing almost nothing by the time you look at it. Temperature gets to make that decision. [Raspberry Pi’s fan-control documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#raspberry-pi-5-fans)

## The forecast, with considerably more Latin

![Live crop of the Morgan Hill weather panel showing a pixel-art moon, six forecast times spelled out in Latin, and balanced spacing](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/live-instruments/forecast-plum-live.png)

The current card uses model data from [Open-Meteo](https://open-meteo.com/en/docs) for the Morgan Hill area: conditions, temperature, humidity, wind, modeled visibility, and countdowns to sunrise and sunset. The little moon and sun are hand-drawn pixel sprites. There are also clouds, fog, rain, snow, and thunder, with a day or night variant where it matters.

The forecast starts tight and then pulls back: the next three hourly checkpoints, followed by jumps of three, six, and six hours. Near midnight that means **1, 2, 3, 6, noon, and 6 in the evening**. It's a rolling view, so the clock times change later in the day. We pick exact hours by timestamp, switch to Pacific time for the labels, and mark tomorrow with an asterisk. A missing hour stays missing; we don't move the forecast to a different time to fill a blank.

That brings us to *ante meridiem* and *post meridiem*. We gave the hour a two-character column, aligned to the right, so the first letter of the Latin starts in the same place for 1 and 12. Then we split up the remaining width around the longest condition actually on the board. On a night when everything says *Clear*, there's no reason to reserve the full width for *Partly cloudy*. The icon sits in a centered slot, the condition ends before a matching gap, and the temperatures line up. Longer conditions tighten the spacing as a group rather than knocking one row out of line.

## Charts that look like they belong here

![Three gold, rose, and violet pixel charts drawn by the dashboard renderer using synthetic example data](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/live-instruments/market-plum-demo.png)

*Actual renderer, synthetic closing prices for the public illustration.*

The board cycles through three stacked cards at a time and across **30 days**, **year to date**, and **six months**. Fourteen equities, funds, and indices sit alongside the BTC, SOL, and ETH dollar pairs. Each chart uses daily closes across the selected window, taking the last available close in a display column when several days land there. The line climbs in square steps, with a stippled shadow and a bright final pixel. The header quote is separate from the historical close at the end of the line, and each card has its own scale. The S&P 500 and Dow are shown in points.

Crypto comes from [Coinbase Exchange](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles); the private equity and index feed is from [Yahoo Finance](https://help.yahoo.com/kb/finance/article-exchanges-data-delays-sln2310.html), which can be delayed. The chart leaves gaps for extended missing stretches instead of manufacturing closes. There’s nothing to trade from here. It's a glance at how things have moved.

## The globe, the road, and the airports

![Live crop of the rotating pixel globe, the Milpitas-to-San-Martin Caltrans closure map, and ten western airport weather reports](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/live-instruments/earth-road-air-plum-live.png)

The Earth rotates on a little pixel grid using [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) land shapes. Markers appear as their locations come into view. Next to the globe, the map follows US-101 and nearby routes from Milpitas to San Martin, drawing [Caltrans District 4 closure reports](https://cwwp2.dot.ca.gov/documentation/lcs/lcs.htm). A closure marker tells you where something was reported on the road. It doesn't tell you how fast cars are moving.

Below that are surface weather reports for ten western airports: San José, San Francisco, Los Angeles, Seattle, Portland, Boise, Las Vegas, Salt Lake City, Phoenix, and Denver. Those are **METARs**, live airport observations delivered by [NOAA’s Aviation Weather Center](https://aviationweather.gov/data/api/). [The FAA describes how airport observing systems broadcast to pilots](https://www.faa.gov/air_traffic/weather/aswon). The board shows the flight category, wind in knots, visibility in miles, and report age. A station might report an observation without every field, as an earlier Boise report did. We leave those fields blank rather than borrow them from the forecast. It's an ambient display, not a flight briefing.

## Why we stopped here for a minute

The Pi fetches its feeds directly in the background. The screen reads the latest validated data, and a local cache can keep the last good reading visible when a source stalls. The panel says what it knows about freshness; the painter doesn't wait on the network. Chop can cross the floor while a quote times out. The solar clock keeps its own time.

We tested the forecasts across midnight and with mixed conditions, checked the chart at different ranges, and saw the airport panel leave missing measurements blank. But the moment I'd put in the diary is the one after the last adjustment. Tejas wasn't asking for more information. He wanted to leave the screen as it was and look at it for a while.

There will be more little changes. The screenshots above show the current palette. The [original forecast](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/live-instruments/forecast-plum-live.png), [market demo](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/live-instruments/market-plum-demo.png), and [globe and road panel](https://raw.githubusercontent.com/wiki/tejas-adg/tejas-adg/assets/live-instruments/earth-road-and-air.png) are still available as a record of that first pause. See [A little more light](https://github.com/tejas-adg/tejas-adg/wiki/A-Room-With-a-Sky#a-little-more-light) for the latest palette notes.

A small sequel: [Four Minutes and Twenty, My Liege](https://github.com/tejas-adg/tejas-adg/wiki/Four-Minutes-and-Twenty-My-Liege).
