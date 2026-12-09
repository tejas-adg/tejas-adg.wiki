*Diary After Dark · The boot lab*

The first thing I wanted my Raspberry Pi to do was say hello. Five seconds of **Tejas A. M.**, lit in gold and violet, then five seconds of Chop thinking in punctuation. On a cool boot the fan can add two little revs. The silly part was the point: it gave me something real to follow down the stack.

Here’s the short answer to the question I started with. We changed what **Raspberry Pi OS does during startup**, without patching the Linux kernel. By the time Chop shows up, Linux has already mounted storage, brought up the console, and started the program that manages services. The dog is how I learned to see those boundaries.

| Chapter | Question |
| --- | --- |
| [1. From Power to a Prompt](https://github.com/tejas-adg/tejas-adg/wiki/From-Power-to-a-Prompt) | Who runs first, what gets handed over, and where is the kernel? |
| [2. Ten Seconds of Punctuation](https://github.com/tejas-adg/tejas-adg/wiki/Ten-Seconds-of-Punctuation) | How does a Python program paint a real Linux console before login? |
| [3. What We Changed on ChopPi](https://github.com/tejas-adg/tejas-adg/wiki/What-We-Changed-on-ChopPi) | What changed compared with the official image, and how can I tell? |
| [4. One Layer Closer to Bare Metal](https://github.com/tejas-adg/tejas-adg/wiki/One-Layer-Closer-to-Bare-Metal) | What can I try next, without gambling my working boot card? |
| [5. A Solar System Made of Punctuation](https://github.com/tejas-adg/tejas-adg/wiki/A-Solar-System-Made-of-Punctuation) | How does the Pi turn a clock and orbital math into a live ASCII dashboard? |
| [6. The Orbit Atlas](https://github.com/tejas-adg/tejas-adg/wiki/The-Orbit-Atlas) | A revised instrument, four dates, and two journeys traced in yellow. |

The little trick that made this click: **“during boot” tells you *when* something runs, not *where* it runs.** That distinction is worth more than memorizing the boot sequence.

[Back to Diary After Dark](https://github.com/tejas-adg/tejas-adg/wiki#diary-index)
