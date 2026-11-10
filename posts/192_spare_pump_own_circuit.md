# The Spare Pump Has Its Own Corrosion Rate

Tuesday 2027-01-12

![The Spare Pump Has Its Own Corrosion Rate](../media/192_spare_pump_own_circuit.png)

The spare pump has not run in three years. Its piping sits in the same circuit as the pump that never stops.

The image is an invented charge pump sheet from my P&ID extraction tests. Eight line numbers. Grouped by service alone they make three circuits, and every CML lands on a line with flow in it.

The image shows the next step: the deadleg candidates pulled out of the same drawing. Three on this sheet. The spare pump suction, the spare pump discharge, and the control valve bypass. Each gets its own circuit, DL-01 to DL-03, with two CMLs: the stagnant end and the tie-in to the live line, or either side of the closed valve.

Why bother? Because the circuit rate does not transfer. Say the live discharge line runs at 0.05 mm/yr with 4.0 mm to spare: 80 years. The same number gets printed for the spare pump's discharge leg, where water can settle and nothing sweeps it out. If that leg runs at 0.4 mm/yr, the 80 years is 10. Nobody knows which, because nobody has a reading there.

API 570 (4th Edition) 6.6.2: "Potentially corrosive deadlegs with CMLs should be tracked in a separate piping circuit from the mainline piping." Its definition of deadlegs in 3.1.21 names spare pump piping and stagnant control valve bypass piping outright.

What the drawing can't tell the tool, and an engineer has to add:
- Which pump really runs. If operations swap A and B every month, neither leg is a permanent deadleg.
- Whether the bypass valve passes.
- Where the low point is. That needs the isometric.
- Whether the leg is potentially corrosive at all. That is a corrosion specialist's call.

On Monday, ask operations for the run hours of each spare pump over the last two years. The ones near zero are your first deadleg circuits.

How many of your deadlegs have their own circuit and at least one reading?

## Requirements quoted

> "Potentially corrosive deadlegs with CMLs should be tracked in a separate piping circuit from the mainline piping."
>
> API 570, 6.6.2

## Note

The sheet is invented for illustration: no real plant, tags or data. Deadlegs are defined in API 570, 4th Edition (2016), 3.1.21, and their inspection is in 6.6.2. The rates are illustrative.
