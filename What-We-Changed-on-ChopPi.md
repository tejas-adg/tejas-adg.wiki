*[ChopPi After Dark](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark) · Chapter 3*

I wanted to know whether we’d touched Linux itself, so we compared the Pi with the **same Raspberry Pi OS Lite 64-bit image** it started from, dated December 5, 2026. We unpacked the official image archive to ordinary files, read its partition contents without booting it, and compared selected files with the running Pi. No USB drive had to be formatted or written.

## The byte test

| Checked on stock and ChopPi | Result | Why it matters |
| --- | --- | --- |
| `kernel_2712.img` and `kernel8.img` | Both matched byte for byte by SHA-256 | We didn’t build a kernel or sneak the intro into a kernel image. |
| `initramfs_2712` | Matched | The Pi 5’s early boot filesystem wasn’t where we put our player. |
| `bcm2712-rpi-5-b.dtb` | Matched | The Pi 5 Model B base hardware description didn’t change. |
| `config.txt` | Matched | The firmware settings file on the card didn’t change. |
| `cmdline.txt` | Different | We did change information passed at boot, including NoCloud provisioning selection. Changing arguments is different from changing the program that receives them. |
| Chop asset files and `chop-intro.service` | Added | The stock boot partition had none of our assets; the stock root filesystem had no service at that path. |
| `/etc/fstab` | Three extra optional USB mounts | The separate storage setup uses filesystem UUIDs instead of whichever drive letters happen to be assigned that boot. |

This comparison covers named files, not every byte on the installed card or the EEPROM. The archive’s SHA-256 was `995fcc1c74bc91003f861cc381847328ac2f9718bf9b3bcf972dbb11862f1a2b`. The live Pi reported kernel `6.18.65+rpt-rpi-2712`; the matched Pi 5 kernel file’s digest starts with `cd596f5efe28`. Downloading a newer “latest” image would be a poor control: a perfectly ordinary upstream update could give us a different hash.

## Provisioning was the messy middle

`cloud-init` takes settings such as a host name, users, and networking and applies them as Linux starts. NoCloud lets it get that information from local seed files. We used the seed and its instance ID to make intended setup changes apply again. That’s startup configuration. The separate, enabled systemd unit is what makes the animation repeat on ordinary boots.

At first the Pi reported `127.0.1.1`. A loopback address is like writing **“this desk”** on an envelope: it identifies the local machine to itself; it doesn’t tell another computer where to deliver it. A monitor and a working login prompt weren’t proof of Wi-Fi. We put a small diagnostic on the card and read it after boot. It showed the connection profile was still trying SAE while the Pi observed WPA2 on the selected network. Correcting the live profile to use WPA-PSK was followed by a successful connection and verified SSH. We didn’t change the router.

The write-up leaves out credentials, keys, home network identifiers, and real device IDs. None of those are needed to reproduce the lesson. The interesting pattern is: *observe the layer that failed, change one thing, and verify at that same layer*.

[Official Pi OS images](https://www.raspberrypi.com/software/operating-systems/) · [Cloud-init boot stages](https://docs.cloud-init.io/en/latest/explanation/boot.html) · [NoCloud data source](https://docs.cloud-init.io/en/latest/reference/datasources/nocloud.html) · [Optional systemd mounts](https://www.freedesktop.org/software/systemd/man/latest/systemd.mount.html#nofail)

[Next: One Layer Closer to Bare Metal](https://github.com/tejas-adg/tejas-adg/wiki/One-Layer-Closer-to-Bare-Metal)
