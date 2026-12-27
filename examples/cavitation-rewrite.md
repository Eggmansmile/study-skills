# Longer example: rewriting a rough note

The note was made up for this test. Both runs used Claude Sonnet 5.6 through `claude -p` with `--safe-mode`, `--setting-sources ""` and an empty system prompt, so no `CLAUDE.md`, memory, output style, plugins or other skills were loaded. Claude Code still adds a few lines of its own, the same in both runs. The "with" run got the text of `SKILL.md` above the prompt. Both could read the course slides. The outputs are from a single run and unedited, apart from the figure lines and heading levels. The prompt was: *Rewrite these rough notes into a section of a study summary for an engineering student. Output only the section, in Markdown.* It was followed by the folder with the course slides and the commands allowed to cut out a figure.

## What differs

The skill was changed twice after seeing this test, so it is not an independent check. Version 0.6.17 gave 734 words, with exam questions and model answers. Version 0.6.18 allowed a rewrite to add nothing and gave 446 words. Version 0.6.19, shown below, allows added explanation from the source again, while examples and exam questions come only on request. The run without the skill was not repeated.

| | Without | With (0.6.19) |
|---|---|---|
| Words (the note has 179) | 574 | 552 |
| Exam questions | None | None |
| Added beyond the note | 80 °C case, extra remedies from the slides | Explanation of the slide graph, worked-out version of the note's example |

The version with the skill is barely shorter than the version without it. The prompt asked for the section only, so it did not list what it added.

## Input

```text
Cavitation + NPSH (rough lecture notes)
- pump: impeller spins, liquid goes outward, low pressure at eye
- cavitation = bubbles. pressure < vapour pressure pv -> boiling even at room temp
- bubbles move to high pressure -> implode -> damage (pitting), noise like gravel, vibration, head drops
- water 20 C: pv about 2.3 kPa. water 80 C: about 47 kPa !! hot water is a problem
- NPSHa = (p_tank - pv)/(rho g) + z - h_loss   (z = liquid level above pump, negative if pump is above tank)
- NPSHr from manufacturer curve, goes up with flow Q. measured at 3% head drop, so at NPSHa = NPSHr there IS already cavitation
- rule: NPSHa > NPSHr + margin (often 0.5 m, depends)
- fixes: lower pump, bigger/shorter suction pipe, fewer bends, no throttle valve on suction side (throttle on discharge!), cool liquid, lower speed, pressurise tank
- example: open tank 101.3 kPa, water 20 C, pump 3 m above water, suction losses 1 m. NPSHa = 10.1 - 3 - 1 = 6.1 m
```

## Without the skill

#### Cavitation and NPSH

##### What happens

The spinning impeller drives liquid outward, which creates a low-pressure zone at its centre (the **eye**). If the local absolute pressure there drops below the **vapour pressure** $p_v$, the liquid boils, even at room temperature.

**Cavitation** is this formation of vapour bubbles and their subsequent collapse:

1. Bubbles form where $p < p_v$.
2. The flow carries them to a region of higher pressure.
3. They implode.

**Symptoms:** pitting damage, a noise like pumping gravel, vibration and a drop in head.

Vapour pressure rises steeply with temperature, so **hot liquids are much more prone to cavitation**:

| Water temperature | $p_v$ (approx.) |
|---|---|
| 20 °C | 2.3 kPa |
| 80 °C | 47 kPa |

##### NPSH (Net Positive Suction Head)

NPSH is the margin between the total absolute head at the pump suction and the vapour pressure head, expressed in metres of liquid.

**Available NPSH** is a property of the **installation**. Calculated from the supply tank:

$$\text{NPSH}_a = \frac{p_\text{tank} - p_v}{\rho g} + z - h_\text{loss}$$

| Symbol | Meaning |
|---|---|
| $p_\text{tank}$ | absolute pressure on the liquid surface |
| $z$ | height of the liquid level above the pump (**negative** if the pump is above the liquid) |
| $h_\text{loss}$ | head loss in the suction line (m) |

At the pump inlet itself (subscript $a$), the same quantity is

$$\text{NPSH}_a = \frac{p_a + \frac{1}{2}\rho v_a^2 - p_v}{\rho g}$$

**Required NPSH** ($\text{NPSH}_r$) is a property of the **pump**. It comes from the manufacturer's curve and increases with flow rate $Q$.

> **Watch out:** $\text{NPSH}_r$ is measured at a **3 % head drop**. At $\text{NPSH}_a = \text{NPSH}_r$ the pump is therefore *already cavitating*.

**Design rule:**

$$\text{NPSH}_a > \text{NPSH}_r + \text{margin}$$

The margin is often 0.5 m, but depends on the application.

##### Maximum flow rate

*[figure from the course slides, not published]*

*A: available NPSH. B: required NPSH plus safety margin. C: pipe characteristic. D: pump characteristic.*

As $Q$ increases, $\text{NPSH}_a$ falls (more suction losses) and $\text{NPSH}_r$ rises. Intersection 2 ($q_{e,2}$) is where available equals required. Including the safety margin, the maximum allowed flow is at intersection 1 ($q_{e,1}$). The operating point (4, where C meets D) must not lie beyond this flow.

##### Remedies

**Increase $\text{NPSH}_a$:**
- Lower the pump or raise the supply tank.
- Make the suction pipe wider and shorter, with fewer bends and valves.
- Never throttle on the suction side; **throttle on the discharge side**.
- Cool the liquid (lowers $p_v$).
- Pressurise the supply tank.

**Reduce $\text{NPSH}_r$:**
- Lower the pump speed.
- Fit an inducer, which pre-rotates the liquid and reduces inlet losses.
- Put pumps in parallel, so each handles less flow.

A booster pump upstream also solves the problem, by raising the pressure at the main pump's inlet.

##### Worked example

**Given:** open tank ($p_\text{tank}$ = 101.3 kPa), water at 20 °C ($\rho \approx$ 998 kg/m³), pump 3 m above the water level, suction losses 1 m.

$$\text{NPSH}_a = \frac{101\,300 - 2\,300}{998 \times 9.81} + (-3) - 1 = 10.1 - 3 - 1 = \mathbf{6.1\ m}$$

With a 0.5 m margin, the pump may have $\text{NPSH}_r$ of at most about 5.6 m at the operating flow rate.

**Same installation with water at 80 °C** ($\rho \approx$ 972 kg/m³, same losses):

$$\text{NPSH}_a = \frac{101\,300 - 47\,000}{972 \times 9.81} - 3 - 1 \approx \mathbf{1.7\ m}$$

The temperature rise alone removes about 4.4 m of available NPSH.

## With `writing-style`

#### Cavitation and NPSH

**Cavitation** is the formation of vapour bubbles in a liquid and their subsequent collapse. In a centrifugal pump, the spinning impeller drives the liquid outward, which creates a low pressure at the centre (the *eye*). If the local pressure drops below the **vapour pressure** $p_v$, the liquid boils, even at room temperature. The flow then carries the bubbles to a region of higher pressure, where they implode.

The implosions cause:

- damage to the surface (*pitting*)
- noise that sounds like gravel
- vibration
- a drop in head

Hot liquids are more prone to cavitation because $p_v$ rises steeply with temperature. For water, it is about 2.3 kPa at 20 °C and 47 kPa at 80 °C.

##### Available and required NPSH

The **Net Positive Suction Head (NPSH)** expresses the margin against boiling at the pump inlet as a height of liquid. The **available** value, $\text{NPSH}_a$, is set by the installation:

$$\text{NPSH}_a = \frac{p_{tank} - p_v}{\rho g} + z - h_{loss}$$

with:

- $p_{tank}$: absolute pressure on the liquid surface in the tank
- $\rho$: density of the liquid
- $g$: gravitational acceleration
- $z$: height of the liquid level above the pump (negative if the pump is above the level)
- $h_{loss}$: head loss in the suction pipe

The slides write the same quantity using the absolute pressure $p_a$ and velocity $v_a$ at the pump inlet:

$$\text{NPSH}_a = \frac{p_a + \frac{\rho v_a^2}{2} - p_v}{\rho g}$$

The **required** value, $\text{NPSH}_r$, is a property of the pump. The manufacturer gives it as a curve that rises with the flow rate $Q$. It is measured at the point where the head has already dropped by 3 %, so **at $\text{NPSH}_a = \text{NPSH}_r$ the pump is already cavitating**. You therefore need a safety margin, often 0.5 m depending on the application:

$$\text{NPSH}_a > \text{NPSH}_r + \text{margin}$$

*[figure from the course slides, not published]*

In the figure, the flow rate $q_e$ is the same quantity as $Q$. Available NPSH (A) falls with flow while required NPSH rises. Point 1, where A meets the required curve plus margin (B), gives the highest acceptable flow $q_{e,1}$. Point 2 lies at a higher flow but leaves no margin. The operating point 4, where the pump curve (D) crosses the pipe curve (C), is below $q_{e,1}$ and therefore acceptable.

##### How to prevent cavitation

| Measure | Why it helps |
|---|---|
| Mount the pump lower | increases $z$ |
| Use a wider or shorter suction pipe with fewer bends | reduces $h_{loss}$ |
| Throttle on the discharge side, never on the suction side | reduces $Q$ without adding suction losses |
| Cool the liquid | lowers $p_v$ |
| Pressurise the tank | increases $p_{tank}$ |
| Lower the pump speed | lowers $\text{NPSH}_r$ |

##### Worked example

**Given:** an open tank ($p_{tank} = 101.3$ kPa) with water at 20 °C ($p_v = 2.3$ kPa, $\rho \approx 998$ kg/m³). The pump is 3 m above the water level ($z = -3$ m) and the suction losses are $h_{loss} = 1$ m.

**Asked:** $\text{NPSH}_a$

**Solution:**

$$\text{NPSH}_a = \frac{p_{tank} - p_v}{\rho g} + z - h_{loss}$$

$$\text{NPSH}_a = \frac{101\,300\ \text{Pa} - 2\,300\ \text{Pa}}{998\ \text{kg/m}^3 \cdot 9.81\ \text{m/s}^2} + (-3\ \text{m}) - 1\ \text{m}$$

$$\text{NPSH}_a = 10.1\ \text{m} - 3\ \text{m} - 1\ \text{m} = 6.1\ \text{m}$$
