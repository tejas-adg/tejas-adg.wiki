*[ChopPi After Dark](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark) · Chapter 2*

The monitor didn’t play the little MP4 we made for preview. It rendered **actual printable ASCII characters** on a Linux virtual terminal. The picture comes from the pattern of characters. The color and cursor motion come from terminal control sequences, like stage directions written between the lines.

## The art path

- We drew the gold-lit **Tejas A. M.** signature in Newsreader Italic and used the Chop thinking sprite for the second scene.
- The prep step sampled each image into a grid of terminal-sized cells. Each cell gets a printable character whose ink coverage approximates its brightness. A space leaves a cell empty; a dense mark fills more of it. Text cells are taller than they are wide, so the grid must account for that or Chop comes out looking squashed.
- The resulting frames live in `ascii-frames.json`. The player checks that tty1 is active and in text mode, opens `/dev/tty1`, fits the frames to the console, and writes their text and color controls. A monotonic clock drives deadlines relative to the start, so a late frame need not delay the rest. The artwork gets two five-second scenes.
- The MP4 and smooth-render assets are still separate on the card. They’re not dependencies of the ASCII player.

## What tells Linux when to do it?

This is the essential unit wiring, with the asset check and timeout included:

```ini
[Unit]
After=local-fs.target
Before=getty@tty1.service
ConditionPathExists=/boot/firmware/chop-intro/ascii_player.py

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/bin/python3 /boot/firmware/chop-intro/ascii_player.py
TimeoutStartSec=16

[Install]
WantedBy=multi-user.target
```

`WantedBy=` is used when the unit is enabled: it lets the normal multi-user boot pull it in. `Before=` is an ordering edge, not a request to start the other service. Because both jobs are part of our normal boot, the intro and the login prompt don’t race for the same screen. `oneshot` means systemd waits for the program to exit before treating its startup as done. `RemainAfterExit=yes` keeps it marked active without leaving a Python process running. The condition skips a missing asset; the timeout keeps a stalled intro from holding up its ordered successors forever.

## A tiny fan cameo

The fan helper uses one of Linux’s existing thermal interfaces in `/sys/class/thermal`. It looks for the expected `pwm-fan` with the expected levels, and only tries the two pulses if the fan is idle and the relevant sensors pass conservative temperature checks. It leaves the governor and trip temperatures configured as they were. The cooler is still the cooler; the bark is optional.

We saw both outcomes on hardware: an earlier cool boot logged two revs, and the boot used for the timing table logged **skipped: temperature not safely below fan limits**. That skip is a passing result. The kernel’s driver still handles the hardware; our Python helper only asks the kernel for a cooling state.

[systemd unit ordering](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html) · [Oneshot service behavior](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) · [Linux thermal interfaces](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)

[Next: What We Changed on ChopPi](https://github.com/tejas-adg/tejas-adg/wiki/What-We-Changed-on-ChopPi)
