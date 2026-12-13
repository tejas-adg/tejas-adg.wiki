# The Last Inch of the Brake Pedal

*December 12, 2026 | Diary After Dark | Virtual co-driver research plan*

The first thing I want my GTA VI co-driver to learn is how to stop a car without making everybody in it nod at once.

There’s a tiny part of a good stop that I love: you’ve made it clear you’re stopping, and just before the wheels quit turning, you ease the pedal a little. You don't creep for half a block. You don't arrive at the line with a little headbutt. I want to see whether I can give a virtual car that same feel. Vice City can wait a minute. The first town on this road trip is an empty test map.

## Research question

How does a local co-driver decide **where to go**, and how does it turn that decision into **precise, smooth motion**? Those are two experiments: navigation chooses a path or stop point; motion control turns that target into steering, throttle, and brake inputs. Start with a learner that gets measured motion and a stop point, but no kinematics equations. That lets us study motion before asking it to read the road. Then ask it to find the same point from the picture. Add route decisions, cinematic tracking, and unfamiliar worlds one variable at a time. The run log should explain the good stops and the bad ones.

**Scope.** Private simulator or authorized single-player experiments only. No real vehicles, public roads, or passengers in this project. Anything that might eventually inform a warning-only professional driver aid is a separate research program, not a feature of this system. The virtual training objective is control quality and decision-making, not a real-world safety score. Every threshold below is a proposed criterion or target, not a measured result.

| Hypothesis | Comparison | Primary records |
| --- | --- | --- |
| Feedback on measured speed improves the stop, not just pedal appearance. | Manual reference vs. scripted pedal ramp vs. speed-tracking controller. | Signed stop error, time-to-stop, creep, and filtered jerk. |
| Fixed chase view is easier to localize from than a detached shot. | Matched chase and cinematic recordings, including lost and ambiguous views. | Frame age, wrong-car lock, first correct reacquisition, and handoff. |
| Navigation and motion can transfer separately. | Freeze settings before grading in the held-out simulator. Then change only one condition. | Route completion, wrong turns, contacts, interventions, and failures. |

For the desk illustration, purchase records, OBS, capture and AWS broadcast plan, see [Four Machines, One Night in Vice City](Four-Machines-One-Night-in-Vice-City#the-first-stream-before-the-whole-room).

## First, give it the road

Start in [BeamNG.drive’s Gridmap](https://www.documentation.beamng.com/official_content/levels/), in daylight, with traffic off, one car, and a fixed camera. Give it a straight axis and a stop marker as data. At first, it doesn't have to find a lane or read a minimap. We can give the test runner the car's progress along that axis and its speed through a supported simulator-side interface, if we verify one in the installed version. If not, start with recorded manual runs and a calibrated input replay; don't call replay a closed-loop driver.

### Experiment one: give it the goal, not the equation

On the first BeamNG runs, the learner gets time-stamped position and velocity, its own pedal commands, and the stop marker as a target. It can try different inputs and see what happened. Score the observed stop error, creep, and smoothness, not how closely it traces a curve I drew. The textbook equations and the hand-designed pedal ramps stay on my side of the bench as references, not inputs, training targets, or rules in the reward. For this comparison, start the small learner from scratch so a pretrained model cannot simply recall the formulas.

Freeze the learner before testing. Run the same starting speed with the marker moved, then move only the starting speed while holding the marker fixed. Use combinations it did not train on. Keep the misses and report accuracy separately from smoothness. If it brakes at the same moment no matter where the marker is, it may have learned the timing of a familiar run, not how to stop at a target.

Then ask a different question: can it predict motion it hasn't seen? On a held-out stretch where acceleration is approximately constant, give the predictor the observed starting state and acceleration estimate, plus the elapsed interval or distance needed for the comparison. Check its predictions against the logged motion and the three constant-acceleration references: `v = v0 + a*t`, `dx = v0*t + 0.5*a*t^2`, and `v^2 = v0^2 + 2*a*dx`. A fixed pedal position is not proof of constant acceleration; check the trace. The gentle stop itself has changing acceleration, so it is a separate test. Matching the reference across unfamiliar runs would be evidence that the model learned useful relationships, not proof that it stores those equations internally.

### Reference runs for comparison

The first exercise is forward, release, brake, hold. Then reverse as a **separate** exercise after the car is stopped, with gear and pedal behavior checked for that car. Start with just one steering axis and two pedals. Keep the car, camera, traction conditions, starting position, and target line the same while comparing runs.

**What smooth means:** Use a cubic Bézier to shape a pedal ramp and compare it with a smooth target-speed curve. A pretty pedal curve doesn't guarantee a pretty stop: the car, tires, and terrain decide what actually happens. Track actual speed against the target and experiment with easing off near zero. **Passing the marker is a measurement, not a reason to end the run.** Keep recording until the car settles to a stop or reaches the same time limit set in advance for every run. If it glides past the line, measure how far it overshot and how smoothly it got there. A gentle miss and an abrupt stop on the mark tell us different things.

One simulation-only starting point is the quintic ease-out `v = v0 × (1 − 10u³ + 15u⁴ − 6u⁵)`, with `u = t/T` over a stop window of duration `T`. Its integrated reference distance is `v0*T/2`. The ideal curve starts and ends with zero acceleration and zero jerk. At 6 m/s over five seconds, its reference distance is 15 m; that's a test input, not a measured result. The log should tell us how close the simulated car really got, how long it crept before stopping, whether it overshot or rolled back, and how sharply acceleration changed. Plot filtered acceleration and jerk alongside the raw speed and the two pedal commands. Compare a manual reference, the Bézier pedal ramp, and the speed-tracking run under identical conditions.

| Gate | What counts as a pass |
| --- | --- |
| Stationary controller test | Each command maps to the intended control; neutral stays neutral through restart and disconnect. |
| Gridmap straight line | Compare repeatability, signed stop error, time-to-stop, creep, and jerk. Keep early stops, overshoots, and runs that never settle within the test window. Watch for throttle and brake fighting each other. |
| First handoff | A physical override wins immediately. A stuck sender, stale frame, or cable pull releases automated inputs without waiting on the model. Neutral is not a brake, so the operator must be ready to stop the car in-game. |
| Transfer test | Add one bend, then the same task with screen pixels only. Try GTA V Story Mode on a quiet route before adding traffic or moving to GTA VI. |

The BeamNG data is a teaching aid, not part of the Xbox project. On Xbox, the co-driver sees ordinary gameplay HDMI and presses ordinary controls from outside the console. No game-code edits, no memory inspection, no radio impersonation, no cloud inference, and no Online automation.

### How to make the result repeatable

Fix the scenario, vehicle setup, starting speed band and stop marker before testing. Save a small set of repeated runs for each approach, including the ugly ones. Compare distributions rather than best takes. Before benchmarking, specify the stop-error tolerance, the jerk filter, the speed and dwell that count as settled, and the time limit. Report stop accuracy and smoothness separately. A run that never settles is labeled **no stop within the window**; log its trajectory rather than treating its last position as a stop. A capture or controller failure is a separate category, not a missed-marker result. Use simulator speed and position for scoring, but keep them out of the visual-only input path. Record run version, camera mode, capture timestamps and control authority so a failure can be replayed without the controller connected.

## Apparatus and input verification

A full Xbox pad has [six analog axes](https://learn.microsoft.com/en-us/windows/uwp/gaming/raw-game-controller): two on each stick, plus both triggers. The straight-line exercise can start with throttle and brake; add steering for the loop. Digital buttons aren't automatically safe to drive as logic-level outputs: the first thing to find out is how the controller senses a switch closure.

The reversible Xbox route is the [Xbox Adaptive Controller](https://assets.xboxservices.com/assets/b8/05/b8055a56-827c-48f8-b8ec-2c7aa66ef069.pdf) with its documented inputs. The custom route is an old, known-good stock controller with its original radio intact. Identify the exact board revision before buying a DAC or opening the pad. Record the controller's reference rail, idle, center and end voltages on each axis, look for any pulsed sampling, and verify how the triggers and button returns are sensed. Don't assume the trigger circuit is the same as a thumbstick. Confirm with an input tester before connecting any external driver.

For this job, **four analog channels and real 12-bit acquisition** matter more than a heroic bandwidth number. Four channels let us compare a reference and three signals in one capture; measure the other axes in a second pass. Use a DMM for the DC baseline and the scope for noise, boot transients, and timing.

Keep this to low-voltage controller work. Verify the ground reference before attaching clips, and don't treat a battery-powered scope as proof that its individual channels are isolated. Never defeat protective earth to make a measurement; use a suitable differential probe when the reference calls for it. [Tektronix probe primer](https://www.tek.com/en/documents/whitepaper/abcs-of-probes-primer)

If the experiment later uses external controller hardware, verify neutral at boot, during power loss, and on stale input. Use an independent watchdog and keep the human override physically available. The simulated car is not automatically braking just because the interface returned to neutral. Keep any capture and recording workload fixed when comparing versions. Use the Acer for early local runs; a different recording host must not change the definition of a pass.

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

### Study the intelligence before asking it to drive for us

For the first experiment I can leave the forces to the simulator and start with kinematics: where the car is, how fast it is moving, and how that motion changes. I want to make a controller that can land a smooth stop, then study what it learned rather than treating the stop as the end of the story. Did it read the marker, recognize the closing distance, or just learn to brake after a familiar number of seconds? In a virtual world I can move the marker, hold the starting speed fixed, and replay the same seconds. An overshoot gives me another result to explain. I don't need to throw it away.

Tesla is a familiar reference for the kind of responsiveness I have in mind. A system intended for public roads has a different job from this experiment. I don't know how Tesla's engineers study their models internally, and I don't need to assume they treat them as black boxes to explain why I want to open mine. The simulator lets me make understanding the decision the main experiment, separately for navigation and motion.

If we train a neural policy, I'd like to find out whether its internal signals give us an early clue before a bad command reaches the simulated pedals. Start by labeling the outcome we can actually observe: for example, throttle when a stop was called for, or hard braking after the car has already passed the target. Then align three records: the model's internal activations, the command it requested, and what the car did. Use matched replays to test whether a candidate signal contributes to the command or merely shows up alongside it. On held-out simulated routes and vehicles, compare it with a simple warning based on the requested command and the car's measured motion. Does looking inside the model buy us any warning time? What does it miss, and how often does it warn on an ordinary maneuver? An activation is a clue, not a measurement of danger on its own.

The sequence I want is **study first, validate in stages, and only then ask where it belongs**. A warning signal that works across several virtual worlds would be a reason to investigate further, not a reason to trust it on a road. Driver assistance or logistics would be a separate program with its own evidence, independent safeguards, and applicable review before real-world use. I think this could lead to better tools. The first thing it has to deliver is an explanation that holds up on a run it hasn't seen.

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
