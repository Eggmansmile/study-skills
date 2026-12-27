# Longer example: rewriting a rough note

The note was made up for this test. Both runs used Claude Sonnet 5.6 through `claude -p` with `--safe-mode`, `--setting-sources ""` and an empty system prompt, so no `CLAUDE.md`, memory, output style, plugins or other skills were loaded. Claude Code still adds a few lines of its own, the same in both runs. The "with" run got the text of `SKILL.md` above the prompt. Both could read the course slides. The outputs are from a single run and unedited, apart from the figure lines and heading levels. The prompt was: *Rewrite these rough notes into a section of a study summary for an engineering student. Output only the section, in Markdown.* It was followed by the folder with the course slides and the commands allowed to cut out a figure.

## What differs

| | Without | With |
|---|---|---|
| Words | 573 | 734 |
| Worked example | Numbers substituted, plus an extra case at 80 °C | Given, Find, Solution with units |
| Symbols | Table, `rho` and `g` missing | Defined under each formula |
| Exam questions | None | Three, with model answers |
| Added beyond the note | 80 °C case, extra remedies from the slides | Second formula from the slides, exam questions |

The version with the skill is easier to check and to study from, but it is clearly longer. Both added material that was not in the note without saying so.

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

##### What causes cavitation

In a centrifugal pump, the spinning impeller drives the liquid outward, which creates a low pressure at the eye (the centre of the impeller, where the liquid enters). If the local pressure drops below the vapour pressure $p_v$, the liquid boils and forms vapour bubbles, even at room temperature. This is **cavitation**.

The flow carries the bubbles to a region of higher pressure, where they implode. These implosions damage the surface (*pitting*) and cause vibration and a noise like gravel. The vapour also disturbs the flow through the impeller, so the pump head drops.

Hot water is more likely to cavitate because its vapour pressure is much higher: about 2.3 kPa at 20 °C, but about 47 kPa at 80 °C. The pressure at the eye therefore reaches $p_v$ much sooner.

##### NPSH available and required

The **net positive suction head** (NPSH) expresses the suction conditions as a height of liquid. $NPSH_a$ (available) is the margin above the vapour pressure that your installation provides at the pump inlet:

$$NPSH_a = \frac{p_a + \frac{\rho v_a^2}{2} - p_v}{\rho g}$$

with:
- $p_a$: absolute pressure at the pump inlet (Pa)
- $v_a$: flow velocity at the pump inlet (m/s)
- $\rho$: density of the liquid (kg/m³)
- $g$: gravitational acceleration (m/s²)

If you start from the liquid surface in the suction tank, you can write this as:

$$NPSH_a = \frac{p_{tank} - p_v}{\rho g} + z - h_{loss}$$

with:
- $p_{tank}$: absolute pressure on the liquid surface (Pa)
- $z$: height of the liquid level above the pump (m), negative if the pump is above the liquid
- $h_{loss}$: head loss in the suction pipe (m)

$NPSH_r$ (required) is what the pump needs. You read it from the manufacturer's curve, and it increases with the flow rate $Q$. It is measured at the point where the head has already dropped by 3 %. At $NPSH_a = NPSH_r$, **the pump is therefore already cavitating**. You need a safety margin, often 0.5 m, although the value depends on the application:

$$NPSH_a > NPSH_r + \text{margin}$$

*[figure from the course slides, not published]*

In the graph, curve A ($NPSH_a$) falls as the flow rate $q_e$ increases, while the required NPSH rises. Their intersection (point 2, at $q_{e,2}$) is where $NPSH_a = NPSH_r$. Curve B adds the safety margin to $NPSH_r$, so the highest flow rate you should allow is $q_{e,1}$ (point 1). Curves C and D are the pipe and pump characteristics.

##### Worked example

**Given:** an open tank with $p_{tank} = 101.3$ kPa, water at 20 °C ($p_v = 2.3$ kPa, $\rho = 998$ kg/m³), a pump 3 m above the water level ($z = -3$ m), suction losses $h_{loss} = 1$ m, and $g = 9.81$ m/s².

**Find:** $NPSH_a$.

**Solution:**

$$NPSH_a = \frac{p_{tank} - p_v}{\rho g} + z - h_{loss}$$

$$NPSH_a = \frac{101\,300\ \text{Pa} - 2\,300\ \text{Pa}}{998\ \text{kg/m}^3 \cdot 9.81\ \text{m/s}^2} + (-3\ \text{m}) - 1\ \text{m}$$

$$NPSH_a = 10.1\ \text{m} - 3\ \text{m} - 1\ \text{m} = 6.1\ \text{m}$$

With a margin of 0.5 m, this installation is acceptable for a pump with $NPSH_r$ below 5.6 m at the operating flow rate.

##### How to prevent cavitation

You can raise $NPSH_a$ or lower $NPSH_r$:

| Measure | Why it helps |
|---|---|
| Place the pump lower | $z$ increases |
| Use a wider or shorter suction pipe with fewer bends | $h_{loss}$ decreases |
| Throttle on the discharge side, never on the suction side | a suction valve adds to $h_{loss}$ |
| Cool the liquid | $p_v$ decreases |
| Pressurise the tank | $p_{tank}$ increases |
| Lower the pump speed | $NPSH_r$ decreases |

##### Exam questions

1. Explain how cavitation arises and why it damages a pump. (*What causes cavitation*)
2. Why is $NPSH_a = NPSH_r$ not a safe operating point? (*NPSH available and required*)
3. An open tank holds water at 20 °C. The pump is 5 m above the water level and the suction losses are 1.5 m. Calculate $NPSH_a$. (*Worked example*)

##### Model answers

1. The pressure at the eye drops below $p_v$, so the liquid boils. The bubbles move to a region of higher pressure and implode, which causes pitting, noise and vibration.
2. $NPSH_r$ is measured at a 3 % head drop, so the pump is already cavitating at that point.
3. $NPSH_a = 10.1\ \text{m} - 5\ \text{m} - 1.5\ \text{m} = 3.6\ \text{m}$
