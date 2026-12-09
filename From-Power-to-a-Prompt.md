*[ChopPi After Dark](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark) · Chapter 1*

Imagine opening a little theater. Someone unlocks the building. Someone turns on the lights and checks the wiring. Someone calls the show. Finally, Chop walks onstage. If the dog makes an entrance before the doors open to the audience, that doesn’t mean he wired the lights.

## The handoffs on a Pi 5

1. **Boot ROM → EEPROM bootloader.** At power-on, startup code built into the chip gets the next stage from onboard EEPROM. The Pi’s bootloader looks for a usable boot device according to its configuration. Ours boots from microSD; mounting USB drives later is a different operation.
2. **Boot firmware → Linux.** The Pi reads the boot partition and its `config.txt`. Firmware selects the kernel image and provides a *device tree*: a hardware map the kernel can use to match devices to drivers. `cmdline.txt` supplies the kernel command line. Here the Pi 5-specific image is `kernel_2712.img`, and the normal setup includes an initramfs.
3. **Kernel → early user space → real root.** Linux sets up core machinery such as memory management, scheduling and drivers. The initramfs is a small filesystem unpacked into RAM. Its `/init` can do the early work needed to find the real root filesystem and hand over to its init program. The final root filesystem is the ext4 partition on the card. The FAT boot partition later appears in Linux at `/boot/firmware`.
4. **systemd → services.** On ChopPi, the long-lived process with PID 1 is `systemd`. It starts a dependency graph of mounts and services. Some jobs overlap. A target groups jobs; it isn’t an instruction to run them all in a single file from top to bottom.
5. **Intro → login.** The intro service starts Python. When it finishes, `getty@tty1.service` can start and offer a login on the first virtual console. That screen can look extremely low-level even though we’re already in user space.

`device tree` is closer to a board description than a driver. It tells Linux what hardware exists and how it’s wired. The driver is the code that makes the device do useful work. If you’ve ever paired a board definition with a peripheral driver in an embedded project, you already have the right mental model.

## One actual boot, not a diagram pretending to be a trace

The journal recorded these times relative to boot:

| Time | Event |
| ---: | --- |
| 7.49 s | `/boot/firmware` mounted |
| 11.30 s | ASCII intro started |
| 13.94 s | NetworkManager service started, while the intro was running |
| 21.62 s | Intro service finished; the tty1 login service started immediately after |
| 25.65 s | Cloud-init’s final service finished on this boot |

Those seconds belong to one run. The important promise is the unit’s explicit order relative to local filesystems and tty1. The intro does not require Wi-Fi or impose an order on cloud-init’s final stage.

Read the blueprints: [Raspberry Pi boot hardware](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#raspberry-pi-bootloader-configuration) · [Pi kernel and initramfs](https://www.raspberrypi.com/documentation/computers/linux_kernel.html) · [AArch64 handoff contract](https://docs.kernel.org/arch/arm64/booting.html).

[Next: Ten Seconds of Punctuation](https://github.com/tejas-adg/tejas-adg/wiki/Ten-Seconds-of-Punctuation)
