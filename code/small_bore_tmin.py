"""Required thickness of small-bore pipe: pressure design against structural minimum.

Follows API 570, 4th Edition (2016), 7.6: the required thickness is the greater
of the pressure design thickness and the structural minimum thickness; 7.2 for
remaining life. Pressure design thickness is ASME B31.3-2016 para. 304.1.2,
eq. (3a): t = PD / (2(SEW + PY)).

Units: mm, MPa, mm/yr, years.
Limits: straight pipe, t < D/6, Y = 0.4 (ferritic steel below the creep range).
The structural minimum is an owner value; 1.8 mm is assumed for the example.
The allowable stress of 138 MPa is also an assumed input: use the value for
your material and temperature.
Threaded pipe needs the thread depth taken off as well. Synthetic readings.
"""
branches = [            # name, outside diameter mm, measured wall mm
    ("DN 20", 26.7, 2.4),
    ("DN 25", 33.4, 2.1),
    ("DN 50", 60.3, 3.2),
]
P_MPA, S_MPA = 4.0, 138.0    # design pressure, allowable stress
E, W, Y = 1.0, 1.0, 0.4      # B31.3 factors, seamless steel
STRUCTURAL_MM = 1.8          # owner structural minimum, assumed
RATE_MM_YR = 0.10

def pressure_thickness_mm(od_mm):
    # ASME B31.3 eq. (3a): t = PD / (2(SEW + PY))
    return P_MPA * od_mm / (2 * (S_MPA * E * W + P_MPA * Y))


for name, od_mm, measured_mm in branches:
    t_pressure = pressure_thickness_mm(od_mm)
    t_required = max(t_pressure, STRUCTURAL_MM)   # API 570 7.6
    life_p = (measured_mm - t_pressure) / RATE_MM_YR   # years
    life = (measured_mm - t_required) / RATE_MM_YR     # years
    print(f"{name}: pressure {t_pressure:.2f} mm,",
          f"{life_p:.1f} yr | required {t_required:.2f} mm,",
          f"{life:4.1f} yr")
assert abs(pressure_thickness_mm(33.4) - 4.0 * 33.4 / (2 * (138.0 + 1.6))) < 1e-12
assert abs(pressure_thickness_mm(33.4) - 0.4785) < 1e-3
assert abs((2.1 - 1.8) / 0.10 - 3.0) < 1e-9
assert abs((2.1 - pressure_thickness_mm(33.4)) / 0.10 - 16.2) < 0.05
assert all(pressure_thickness_mm(od) < STRUCTURAL_MM for _, od, _ in branches)
