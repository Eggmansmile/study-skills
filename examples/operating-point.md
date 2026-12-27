# Longer example: explaining an operating point

Both runs used Claude Sonnet 5.6 through `claude -p` with `--safe-mode`, `--setting-sources ""` and an empty system prompt, so no `CLAUDE.md`, memory, output style, plugins or other skills were loaded. Claude Code still adds a few lines of its own, the same in both runs. The "with" run got the text of `SKILL.md` above the prompt. Both could read the course slides. The outputs are from a single run and unedited, apart from the figure lines and heading levels. The prompt was: *Explain to an engineering student how the operating point of a centrifugal pump in a piping system is determined, what changes when you throttle a valve and what changes when you lower the pump speed, and why one of the two costs more energy.* It was followed by the folder with the course slides and the commands allowed to cut out a figure.

## What differs

| | Without | With |
|---|---|---|
| Words | 658 | 715 |
| Worked example | Own numbers, results in one table | Given, Asked, Solution with every step |
| Traps | Says the speed must drop to 83 %, not 70 % | Says flow does not follow speed with static head, without that number |
| Made-up numbers | Flagged | Flagged, and one claim marked as not from the slides |

No clear winner. The version without the skill is shorter and easier to compare at a glance. The version with it shows more of the calculation.

## Without the skill

#### 1. The operating point: two curves, one intersection

**The pump curve** says how much head H the pump *delivers* at each flow Q, at a given speed. It falls as Q rises, because of blade shape, friction losses and shock losses. It belongs to the pump.

**The system curve** says how much head the piping *requires* to push a flow Q through it. It follows from Bernoulli between the suction and discharge reservoirs:

$$H_{sys}(Q)=\underbrace{\Delta z+\frac{\Delta p}{\rho g}}_{\text{static part}}+\underbrace{kQ^2}_{\text{losses}}$$

The static part (height and pressure difference) doesn't depend on flow. The losses in pipes, bends and valves grow roughly with Q² in turbulent flow. The course often uses pressure instead of head: p_man = ρgH.

**The operating point (werkingspunt)** is where H_pump(Q) = H_sys(Q). You don't get to choose Q directly. If the flow were lower, the pump would supply more head than needed and the fluid would accelerate. If it were higher, the flow would slow down. (This self-correction can fail if the pump curve has a rising part, which gives unstable operation.)

#### 2. Throttling: you change the system curve

Closing a valve increases k. The system curve gets **steeper**, its starting point stays put, and the pump curve doesn't move. The operating point slides **up and to the left** along the pump curve: less flow, *more* head.

In this course figure (head in feet), each steeper curve is a more closed valve:

*[figure from the course slides, not published]*

#### 3. Lowering the speed: you change the pump curve

The system curve stays put and the pump curve moves **down and to the left**, following the similarity laws:

$$Q\sim n,\qquad H\sim n^2,\qquad P\sim n^3$$

The operating point slides down the system curve: less flow and *less* head. In the figure below, read it from **c to a** for a speed reduction.

*[figure from the course slides, not published]*

#### 4. Why throttling costs more

The power drawn at the shaft is

$$P=\frac{\rho g\,Q\,H}{\eta}$$

For the same reduced flow, both methods have the same Q, but throttling has a much higher H. The pipes and the lift don't need that extra head, so the valve destroys it, turning it into heat.

**Example** (made-up numbers, water):
- Pump at full speed: H = 25 − 0.0005 Q² (H in m, Q in m³/h)
- System: H = 10 + 0.001 Q²
- Initially Q = 100 m³/h and H = 20 m. You want **70 m³/h**.

| | Original | Throttled | Reduced speed |
|---|---|---|---|
| Q (m³/h) | 100 | 70 | 70 |
| Pump head (m) | 20 | 22.6 | 14.9 |
| Hydraulic power ρgQH (kW) | 5.5 | 4.3 | 2.8 |
| Efficiency η (assumed) | 0.75 | 0.68 | 0.73 |
| Shaft power (kW) | 7.3 | 6.3 | 3.9 |

The system only needs 14.9 m at 70 m³/h. When throttling, the other 7.7 m is lost across the valve. Speed control uses almost 40% less shaft power here.

Throttling does lower the power compared with full flow (for a typical radial pump), but by far less than slowing down does. Efficiency also tends to favour speed control: throttling pushes the pump away from its best efficiency point, while a speed change shifts that point towards lower flows along with you.

#### Two traps

- **Don't apply n³ blindly to a system with static head.** The similarity laws relate corresponding points *of the pump*, not two operating points of any system. Here the speed must drop to about **83%**, not 70%. At 70% speed you would get only about 39 m³/h. The simple shortcut Q ∼ n holds for the operating point only when the static part is zero.
- **Speed control doesn't always win by much.** A variable-speed drive costs money and has its own losses. If static head dominates, the saving shrinks, and slowing too far can leave the pump running very inefficiently or delivering nothing. For small or occasional adjustments, a valve can be the sensible choice.

## With `writing-style`

#### Operating point

A centrifugal pump in a piping system runs where **the head the pump delivers equals the head the system requires** at the same flow rate. That intersection is the *operating point* (*werkingspunt*).

The **pump curve** $H_{pump}(Q)$ belongs to the pump at one speed $n$. For the pumps here it falls as the flow rate $Q$ increases. The **system curve** belongs to the piping:

$$H_{sys} = H_{st} + kQ^2$$

with:
- $H_{st}$: the static head, the height and pressure difference to overcome even at zero flow
- $k$: the resistance coefficient of pipes, bends and valves (roughly constant in turbulent flow)

The point is stable in the usual case of a falling pump curve. If the flow is momentarily too high, the system asks more head than the pump gives, so the liquid slows down. If the flow is too low, the surplus head accelerates it.

#### Throttling or slowing down

*[figure from the course slides, not published]*

**Throttling changes the system curve.** Closing a valve increases $k$, so the parabola gets steeper while starting at the same $H_{st}$. In the figure, the operating point moves left and up along the unchanged pump curve. You get less flow, but the pump now delivers *more* head than the pipes need. The surplus is dissipated across the valve.

**Lowering the speed changes the pump curve.** The system curve stays put and the pump curve shifts down, so the operating point moves left and down along the system curve. The pump only delivers the head that the piping needs.

For similar operating points of the same pump, the affinity laws give $Q \sim n$, $H \sim n^2$ and $P \sim n^3$, with $P$ the power. Similar points lie on a parabola through the origin, such as A to B in the next figure.

*[figure from the course slides, not published]*

Your system curve starts at $H_{st}$, not at the origin. **With static head, halving the speed therefore does not halve the flow.** The flow drops by more than half, and it can stop altogether.

#### Why throttling costs more: an example

The shaft power is

$$P = \frac{\rho g Q H}{\eta}$$

with $\rho$ the density, $g$ the gravitational acceleration, $H$ the pump head and $\eta$ the pump efficiency.

**Given** (numbers and efficiencies made up for illustration):
- Water, $\rho$ = 1000 kg/m³, $g$ = 9.81 m/s²
- At full speed $n_0$: $H_{pump} = 40 - 0.004Q^2$ (H in m, Q in m³/h)
- $H_{st}$ = 10 m, present flow $Q_1$ = 60 m³/h with $\eta_1$ = 0.75
- Efficiency at the new flow: 0.72 when throttling, 0.74 with reduced speed

**Asked:** the power for $Q_2$ = 45 m³/h with each method.

**Solution**

*Present situation:*

$$H_1 = 40 - 0.004 \cdot 60^2 = 25.6\ \text{m}$$

$$k = \frac{H_1 - H_{st}}{Q_1^2} = \frac{25.6 - 10}{60^2} = 0.004333\ \text{m/(m³/h)}^2$$

$$P_1 = \frac{\rho g Q_1 H_1}{\eta_1} = \frac{1000 \cdot 9.81 \cdot (60/3600) \cdot 25.6}{0.75} = 5.58\ \text{kW}$$

*Throttling:* the pump stays on its original curve.

$$H = 40 - 0.004 \cdot 45^2 = 31.9\ \text{m}$$

$$P = \frac{1000 \cdot 9.81 \cdot (45/3600) \cdot 31.9}{0.72} = 5.43\ \text{kW}$$

*Lower speed:* the head only has to match the original system curve.

$$H = H_{st} + kQ_2^2 = 10 + 0.004333 \cdot 45^2 = 18.8\ \text{m}$$

The pump curve at speed ratio $r = n/n_0$ follows from the affinity laws:

$$H = 40r^2 - 0.004Q^2$$

$$18.8 = 40r^2 - 0.004 \cdot 45^2 = 40r^2 - 8.1 \Rightarrow r = \sqrt{26.9/40} = 0.82$$

$$P = \frac{1000 \cdot 9.81 \cdot (45/3600) \cdot 18.8}{0.74} = 3.11\ \text{kW}$$

Throttling barely saves anything (5.58 to 5.43 kW), while reducing the speed to 82% uses **2.32 kW less than throttling**. The main reason is the 31.9 − 18.8 = 13.1 m of head that the pump produces only for the valve to destroy it.

#### Limits of this conclusion

- **Static head:** the more of the total head is static, the less speed reduction saves. At low speed the pump may also fail to reach $H_{st}$ (here below $r = 0.5$, since $40r^2 < 10$).
- **Efficiency:** $\eta$ at the new point depends on the pump and system, so read it from the pump's efficiency curves.
- **Drive losses:** a variable-speed drive has losses of its own, which the example ignores. This point is general knowledge, not something I took from the slides.
