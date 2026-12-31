# Reproducing the reversal

The parts vector starts with 2R branches in low-to-high bit order,
then R links in the same direction and a final grounded 2R termination
at bit zero. The output is the high-bit node. Each branch switches to
ground or 3.3 V. The default output has no load.

At each node combine the previous Thevenin source with the bit source
by conductance weighting. Add the next series R before repeating.
The independent solver instead balances node currents.

Endpoint LSB = (last voltage − first voltage)/(number of codes − 1).
INL measures deviation from that endpoint line in LSB. DNL is the
step divided by endpoint LSB minus one. A value below −1 means a
downward step. These metrics cancel pure gain error.

## Experiments

- Run `python3 sensitivity.py`. At 127 → 128 all seven lower bits
  switch off. The high branch is 20199.496 ohms. Restoring it to
  20000 increases this step by 16.313 mV. Check every other step
  before concluding that a part replacement fixes the whole curve.
- Run `python3 compensate.py`. Selecting nearest codes reduces maximum
  absolute error from 12.24 to 8.10 mV but uses only 254 distinct codes.
- Run `python3 corners.py`. At six bits and ±2%, 438 of 4096 discrete
  corners reverse even though none of the 200 random draws did.
  Corners are equally enumerated, not weighted by probability.
- Run `python3 spice.py > example.cir` to inspect the code 128 wiring.
  The deck generator has structural tests. No SPICE run is claimed.

For bench comparison, measure each resistance and substitute the ordered
values into curve(). Sweep a buffered output after settling and compare
adjacent differences. The model ignores switch resistance, thermal drift,
transients and reference sag. Independent uniform errors cannot predict
production yield for a matched network.
