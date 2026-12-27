# Longer example: rewriting a rough note

The same rough note was rewritten by Claude Sonnet, once without and once with `writing-style`. Both runs used `claude -p --safe-mode`, so no `CLAUDE.md`, memory, plugins or other skills were loaded. The outputs are unedited, from a single run. The note was made up for this test. The prompt was: *Rewrite these rough notes into a section of a study summary for an engineering student. Output only the section, in Markdown.*

## What differs

| | Without | With |
|---|---|---|
| Words | 477 | 559 (459 without the exam questions) |
| Hot water | Table with two values | Two values plus why it matters |
| Symbols | Table | List under the formula |
| Exam questions | None | Three, with the section that answers each |
| Worked example | Shows the substitution with numbers | Skips it: `10.1` appears without saying where it comes from |

Both keep the facts of the note. The skill version links cause and effect a bit more and adds exam questions. It is not shorter, and its worked example is weaker.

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

#### Cavitation and Net Positive Suction Head (NPSH)

##### What causes cavitation

In a centrifugal pump, the spinning impeller drives liquid outward, creating a region of low pressure at the impeller inlet (the **eye**). If the local absolute pressure falls below the liquid's **vapour pressure** $p_v$, the liquid boils and forms vapour bubbles, even at room temperature.

The bubbles are then carried into regions of higher pressure, where they collapse violently (**implosion**). The consequences are:

- pitting damage to the impeller and other surfaces
- noise, often described as sounding like gravel in the pump
- vibration
- a drop in pump head

##### Effect of temperature

Vapour pressure rises steeply with temperature, so **hot liquids cavitate much more easily**.

| Water temperature | Vapour pressure $p_v$ (absolute) |
|---|---|
| 20 °C | ≈ 2.3 kPa |
| 80 °C | ≈ 47 kPa |

##### NPSH available and required

**NPSH available (NPSHa)** is a property of the *system*. It is the head at the pump suction in excess of the vapour pressure head:

$$\text{NPSHa} = \frac{p_\text{tank} - p_v}{\rho g} + z - h_\text{loss}$$

| Symbol | Meaning |
|---|---|
| $p_\text{tank}$ | absolute pressure on the liquid surface in the supply tank |
| $p_v$ | absolute vapour pressure at the liquid temperature |
| $\rho$ | liquid density |
| $g$ | gravitational acceleration |
| $z$ | height of the liquid surface above the pump (**negative** if the pump is above the surface) |
| $h_\text{loss}$ | head loss in the suction line |

**NPSH required (NPSHr)** is a property of the *pump*. It is read from the manufacturer's curve and increases with flow rate $Q$.

> **Important:** NPSHr is measured at the point where the pump head has already dropped by 3%. At NPSHa = NPSHr, **cavitation is already occurring**.

The design rule therefore includes a safety margin:

$$\text{NPSHa} > \text{NPSHr} + \text{margin}$$

A margin of 0.5 m is common, but the appropriate value depends on the application.

##### Preventing cavitation

**Raise NPSHa:**

- Lower the pump relative to the liquid surface.
- Use a larger or shorter suction pipe with fewer bends.
- Do not throttle on the suction side. Put the throttle valve on the **discharge** side.
- Cool the liquid.
- Pressurise the supply tank.

**Lower NPSHr:**

- Reduce the pump speed.

##### Worked example

**Given:** an open tank ($p_\text{tank}$ = 101.3 kPa) holds water at 20 °C. The pump is 3 m above the water surface, and the suction losses are 1 m.

**Solution:** here $z = -3$ m, and taking $\rho \approx 998$ kg/m³:

$$\text{NPSHa} = \frac{(101.3 - 2.3)\times 10^3}{998 \times 9.81} - 3 - 1 \approx 10.1 - 4 = \mathbf{6.1\ m}$$

For this installation to be acceptable with a 0.5 m margin, the pump's NPSHr at the operating flow rate must be below 5.6 m.

## With `writing-style`

#### Cavitation and NPSH

##### How cavitation damages a pump

Cavitation is the formation of vapour bubbles in a liquid whose local pressure drops below its vapour pressure $p_v$. The liquid then boils, even at room temperature. In a centrifugal pump, the spinning impeller drives the liquid outward, which creates a low pressure at the impeller inlet (the *eye*). That is where bubbles can form.

The flow then carries the bubbles to a region of higher pressure, where they implode. These implosions damage the surface (*pitting*) and cause vibration and a noise like gravel. The pump head also drops.

Hot water cavitates much more easily because its vapour pressure is far higher: about 2.3 kPa at 20 °C, but about 47 kPa at 80 °C. The pressure therefore has to drop much less before the water boils.

##### Available and required NPSH

The Net Positive Suction Head (NPSH) expresses the suction conditions as a height of liquid. The **available** value, $NPSH_a$, follows from the installation and tells you how much head the liquid has above its vapour pressure at the pump inlet:

$$NPSH_a = \frac{p_{tank} - p_v}{\rho g} + z - h_{loss}$$

with:
- $p_{tank}$: absolute pressure on the liquid surface in the tank
- $\rho$: liquid density
- $g$: gravitational acceleration
- $z$: height of the liquid level above the pump (negative if the pump is above the tank)
- $h_{loss}$: head loss in the suction line

The **required** value, $NPSH_r$, is a property of the pump. You read it from the manufacturer's curve, and it increases with the flow rate $Q$. It is measured at the point where the head has dropped by 3%. At $NPSH_a = NPSH_r$ the pump is therefore **already cavitating**, so you need a margin:

$$NPSH_a > NPSH_r + \text{margin}$$

The margin is often 0.5 m, but it depends on the case.

##### Worked example

A pump stands 3 m above the water level of an open tank ($p_{tank}$ = 101.3 kPa). The water is at 20 °C and the suction losses are 1 m. Because the pump is above the tank, $z = -3$ m:

$$NPSH_a = 10.1 - 3 - 1 = 6.1 \text{ m}$$

With a margin of 0.5 m, this installation is acceptable if the pump's $NPSH_r$ is below 5.6 m at the operating flow rate.

##### How to prevent cavitation

You can raise $NPSH_a$ or lower $NPSH_r$ in the following ways:

- **Lower the pump**, which increases $z$.
- **Reduce the suction losses** $h_{loss}$.
  - Use a wider or shorter suction pipe with fewer bends.
  - Throttle on the discharge side, never on the suction side.
- **Cool the liquid**, which lowers $p_v$.
- **Pressurise the tank**, which increases $p_{tank}$.
- **Reduce the pump speed**, which lowers $NPSH_r$.

##### Exam questions

1. Why do cavitation bubbles form at the eye of the impeller, and why does the damage occur when they move on? (*How cavitation damages a pump*)
2. A pump operates at $NPSH_a = NPSH_r$. Is it free of cavitation? Explain. (*Available and required NPSH*)
3. An open tank holds water at 20 °C. The pump stands 5 m above the water level, the suction losses are 1.5 m and $NPSH_r$ is 3.5 m. Is a margin of 0.5 m met, and what could you change if it is not? (*Worked example* and *How to prevent cavitation*)
