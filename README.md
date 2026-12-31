# DAC-Ladder

Why might an 8-bit DAC produce less voltage when its code goes up?
Simulate a 10 kΩ / 20 kΩ R–2R network and inspect every step.

## Quick start

Use Python 3.10+ from the repository root. The CLI needs only the standard library.

```sh
python3 -m unittest
python3 export.py --bits 8 --pct 1 --seed 107 > run.csv
python3 sweep.py
```

Compare run.csv with example.csv. Code 127 gives 1.648669494 V and
code 128 gives 1.638367827 V. The step error is −1.799 LSB.

For the interactive plots install PyQt5 in your Python environment.

```sh
python3 -m pip install PyQt5
python3 viewer.py
python3 check_gui.py
```

Set tolerance to 0.1% and watch the minimum step change. Both vertical
axes rescale automatically. DNL is plotted at the starting code.

The sweep uses seeds 0–199 for each setting. At eight bits 26 of 200
simulated ladders reversed at ±1%, compared with zero at ±0.1%.
See [lab notes](LAB.md) for equations, compensation, corner cases
and model limitations. All results are simulations.
