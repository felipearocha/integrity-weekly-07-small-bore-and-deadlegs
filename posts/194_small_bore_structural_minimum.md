# The Drain Needs 0.48 mm for Pressure. Do Not Believe It.

Thursday 2027-01-14

![The Drain Needs 0.48 mm for Pressure. Do Not Believe It.](../media/194_small_bore_structural_minimum.png)

A DN 25 drain reads 2.1 mm. The pressure calculation says it needs 0.48 mm. Sixteen years of life, or three?

The line is thin, somebody runs the ASME B31.3 pressure formula to see how bad it is, and the answer is almost comforting. At 4.0 MPa and an assumed allowable stress of 138 MPa, a DN 25 pipe needs 0.48 mm to hold pressure. At 0.10 mm/yr, a 2.1 mm wall has 16.2 years.

The wrong move is stopping there. Pressure is not what breaks small pipe. A DN 25 nipple with half a millimetre of wall would hold 4.0 MPa and fold the first time someone stood on it or hung a valve on it.

API 570 (4th Edition) 7.6: "The required thickness of a pipe shall be the greater of the pressure design thickness or the structural minimum thickness."

The greater of. For small bore at ordinary pressures the structural minimum wins. With an assumed owner value of 1.8 mm, the code on the image gives:

DN 20 at 2.4 mm: 20.2 years by pressure, 6.0 by required thickness.
DN 25 at 2.1 mm: 16.2 years by pressure, 3.0.
DN 50 at 3.2 mm: 23.4 years by pressure, 14.0.

Three years changes the plan. Under 4 years of remaining life the thickness interval is 2 years at most, and this drain belongs on a replacement list, not a monitoring list.

Two things the code on the image does not do. It does not pick the structural minimum: that is an owner table, and API 570 7.6 points to API 574 for default values. And it ignores threads. A threaded nipple has lost the thread depth before corrosion starts, so its real margin is smaller still.

On Monday, check which thickness your database holds as "required" for lines DN 50 and under. If it is the pressure number, every small-bore remaining life in the system is too long.

What structural minimum does your site use for DN 25, and where did it come from?

## Requirements quoted

> "The required thickness of a pipe shall be the greater of the pressure design thickness or the structural minimum thickness."
>
> API 570, 7.6

## Note

The code on the image runs as shown. Pressure design thickness follows ASME B31.3 (2016) eq. (3a) with assumed inputs: S = 138 MPa, E = W = 1, Y = 0.4. The 1.8 mm structural minimum is an assumed owner value and the readings are synthetic.
