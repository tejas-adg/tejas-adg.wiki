*[ChopPi After Dark](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark) · Chapter 4*

The terminal feels close to the metal because it strips the desktop away. The useful measure is what our program depends on. It needs Python, files, a kernel console device, a fan driver, and systemd to start it. That is a satisfying systems project. A bare-metal program would have to take on jobs Linux did for us.

## Try the read-only tour first

```sh
uname -r
ps -p 1 -o pid,comm,args
systemctl cat chop-intro.service
systemctl show chop-intro.service -p After -p Before
journalctl -b -u chop-intro -u getty@tty1 -o short-monotonic
systemd-analyze critical-chain getty@tty1.service
```

Read that last command as “one timing chain,” not “everything that happened on the machine.” Services can start in parallel. Look at two journal excerpts next to each other to see that on a real boot.

## Three rungs down

1. **Same layer, less scaffolding.** Reimplement a tiny console scene in C. Start with writing one string to a test terminal; then deliberately trace `openat` and `write` with `strace`. You’ll see exactly where your process asks the kernel for help.
2. **Keep Linux, study its interface to hardware.** Pick one read-only device or driver, like a thermal sensor. Follow its sysfs attribute to the driver source. Look at the device tree to see how the board describes it. If we bring out the AI HAT, do the same for whatever interface it actually uses once we identify the model, rather than assuming a particular bus.
3. **Take Linux out of the exercise.** Write the smallest freestanding program you can make observable: initialize a UART and print one line. Do it on an emulator or a separate expendable boot image, not our working card. Then ask where the stack came from, who initialized RAM, where the instruction pointer landed, and how the bytes got to the pins. That’s the bare-metal question in its purest form.

The through line is the same one I learned in embedded work: start with an output you can recognize, then follow it backward until you can name every handoff. This time the recognizable output happened to be a dog made of punctuation.

[Back to the boot lab](https://github.com/tejas-adg/tejas-adg/wiki/ChopPi-After-Dark)
