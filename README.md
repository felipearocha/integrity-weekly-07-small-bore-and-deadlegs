# Small bore and deadlegs

[![CI](https://github.com/felipearocha/integrity-weekly-07-small-bore-and-deadlegs/actions/workflows/ci.yml/badge.svg)](https://github.com/felipearocha/integrity-weekly-07-small-bore-and-deadlegs/actions/workflows/ci.yml)

Week of 2027-01-11 to 2027-01-15. Working notes on one integrity engineering problem: the posts, the code behind the numbers, and tests that hold the code to a hand calculation.

## Run it

```
pip install -r requirements-dev.txt
pytest -q
python code/small_bore_tmin.py
```

Python 3.11 or newer.

## Code

| File | What it computes |
|---|---|
| [`code/small_bore_tmin.py`](code/small_bore_tmin.py) | Required thickness of small-bore pipe: pressure design against structural minimum. |

Each script states its basis in the docstring, runs on synthetic data, and checks its own result against a hand calculation. The tests also confirm the printed output is the one published.

## Posts

| Day | Post | Format |
|---|---|---|
| Monday | [Small Bore Is Optional, Except Where It Is Not](posts/191_small_bore_is_not_optional.md) | text-only |
| Tuesday | [The Spare Pump Has Its Own Corrosion Rate](posts/192_spare_pump_own_circuit.md) | single image |
| Wednesday | [Why Inspecting a Vibrating Branch Does Not Save It](posts/193_vibrating_branch_nde_route.md) | single image |
| Thursday | [The Drain Needs 0.48 mm for Pressure. Do Not Believe It.](posts/194_small_bore_structural_minimum.md) | single image |
| Friday | [900 Deadlegs and One Inspection Budget](posts/195_rank_900_deadlegs.md) | carousel |

## Scope and limits

- All data and drawings are synthetic. No plant, tag or operating data from any facility.
- The code is a worked example for engineers, not a certified calculation. Confirm every requirement against the edition of the standard that governs your equipment.
- Short quotations from standards are identified with their section. Standards are the property of their publishers and are not reproduced here.

## License

MIT for the code. See [LICENSE](LICENSE).
