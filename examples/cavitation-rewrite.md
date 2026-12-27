# Longer example: rewriting a rough note

The note was made up for this test. Both runs used Claude Sonnet 5.6 through `claude -p` with `--safe-mode`, `--setting-sources ""` and an empty system prompt, so no `CLAUDE.md`, memory, output style, plugins or other skills were loaded. Claude Code still adds a few lines of its own, the same in both runs. The "with" run got the text of `SKILL.md` above the prompt. Both could read the course slides. The outputs are from a single run and unedited, apart from the figure lines and heading levels. The prompt was: *Rewrite these rough notes into a section of a study summary for an engineering student. Output only the section, in Markdown.* It was followed by the folder with the course slides and the commands allowed to cut out a figure.

## What differs

The first run with the skill (version 0.6.17) gave 734 words, with exam questions and model answers. The rule for rewriting was then tightened (0.6.18) so that a rewrite adds nothing, and this run was repeated. The skill was changed after seeing this test, so it is not an independent check.

| | Without | With (0.6.18) |
|---|---|---|
| Words (the note has 179) | 573 | 446 |
| Exam questions | None | None |
| Added beyond the note | 80 °C case, extra remedies from the slides | Explanation of the slide graph |

The version with the skill is shorter. It is still much longer than the note and it still added a little.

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

**Cavitation** is the formation of vapour bubbles in a liquid where the pressure drops below the vapour pressure $p_v$. The liquid then boils, even at room temperature. In a centrifugal pump, the spinning impeller drives the liquid outward, which creates a low pressure at the eye of the impeller.

The flow carries the bubbles to a region of higher pressure, where they implode. The implosions damage the pump (pitting) and cause vibration and a noise like gravel. The pump head also drops.

Hot liquids cavitate more easily because $p_v$ rises with temperature. For water, $p_v$ is about 2.3 kPa at 20 °C but about 47 kPa at 80 °C.

##### Available and required NPSH

The **available Net Positive Suction Head**, $\mathrm{NPSH_a}$, follows from the installation:

$$\mathrm{NPSH_a} = \frac{p_\text{tank} - p_v}{\rho g} + z - h_\text{loss}$$

with:
- $p_\text{tank}$: pressure on the liquid surface in the tank
- $\rho$: liquid density
- $g$: gravitational acceleration
- $z$: height of the liquid level above the pump (negative if the pump is above the liquid level)
- $h_\text{loss}$: head loss in the suction line

The **required NPSH**, $\mathrm{NPSH_r}$, is read from the manufacturer's curve and increases with flow rate $Q$. It is measured at the point where the head has dropped by 3 %. At $\mathrm{NPSH_a} = \mathrm{NPSH_r}$ the pump is therefore **already cavitating**, so you need a margin (often 0.5 m, depending on the case):

$$\mathrm{NPSH_a} > \mathrm{NPSH_r} + \text{margin}$$

*[figure from the course slides, not published]*

In the graph, the flow rate is called $q_e$. Curve A ($\mathrm{NPSH_a}$) falls with increasing flow, while $\mathrm{NPSH_r}$ rises. Curve B is $\mathrm{NPSH_r}$ plus the safety margin, so its intersection with A (point 1) gives the maximum flow rate to use, $q_{e,1}$. At point 2 there is no margin left.

##### How to prevent cavitation

You can raise $\mathrm{NPSH_a}$ or lower $\mathrm{NPSH_r}$:

- **Increase $z$:** place the pump lower.
- **Reduce $h_\text{loss}$:** use a wider or shorter suction pipe with fewer bends. Throttle on the discharge side, because a throttle valve on the suction side adds head loss there.
- **Lower $p_v$:** cool the liquid.
- **Raise $p_\text{tank}$:** pressurise the tank.
- **Lower $\mathrm{NPSH_r}$:** reduce the pump speed.

##### Worked example

**Given:** an open tank with water at 20 °C, so $p_\text{tank}$ = 101.3 kPa, $p_v$ = 2.3 kPa and $\rho \approx$ 1000 kg/m³. The pump is 3 m above the water ($z = -3$ m) and $h_\text{loss}$ = 1 m.

**Asked:** $\mathrm{NPSH_a}$.

**Solution:**

$$\mathrm{NPSH_a} = \frac{p_\text{tank} - p_v}{\rho g} + z - h_\text{loss}$$

$$\mathrm{NPSH_a} = \frac{101\,300\ \text{Pa} - 2\,300\ \text{Pa}}{1000\ \text{kg/m}^3 \cdot 9.81\ \text{m/s}^2} + (-3\ \text{m}) - 1\ \text{m}$$

$$\mathrm{NPSH_a} = 10.1\ \text{m} - 3\ \text{m} - 1\ \text{m} = 6.1\ \text{m}$$
