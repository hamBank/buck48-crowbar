# buck48-crowbar rev K — specification

Efficiency and thermal figures are calculated estimates, not bench measurements.

## Electrical ratings

| Parameter | Value | Basis |
|---|---|---|
| Input voltage, nominal | 48V DC | Design target |
| Input voltage, continuous max | 51V | SMBJ51A stand-off; TVS conducts from 56.7V min |
| Input voltage, absolute max | 80V transient | LMR38020 rating; TVS clamps first |
| Input voltage, minimum | ≈ Vout / 0.9 + 1V (≈ 15V for 12V, ≈ 35V for 31V) | 300ns max off-time at ~300kHz plus drops |
| Main output settings (J3) | 1.5, 1.8, 2.5, 3.3, 5.0, 12, 31V | Vout = 1.0V × (1 + 100k / Rsel) |
| Setpoint accuracy | ±2% | ±1.5% reference plus 1% resistors |
| Main output current | 2A continuous | LMR38020 rating |
| Current limit | 2.6A min, 3.2A typ (peak inductor) | High-side limit, then hiccup |
| Main output power, max | 62W at 31V; 24W at 12V; 10W at 5V | Vout × 2A |
| 5V aux (J6) | 5.02V, 1A continuous; 2A with light main load | 100k / 24.9k divider |
| Input current at 48V, full load | ≈ 1.4A at 31V/2A; ≈ 0.65A at 12V/2A + 5V/1A | |
| Switching frequency | ≈ 300kHz both rails, PFM at light load | RT = 86.6k |
| No-load input power | ≈ 0.17W | Blue input LED plus ≈ 65mW in the fuse-blown indicator resistor |
| Output capacitance | 6 × 10µF 50V X7R (main); 2 × 22µF 25V (aux) | Effective capacitance falls with DC bias |

At the 1.5V and 1.8V settings the required on-time is near the LMR38020's minimum, so the chip may lower its frequency there; regulation is unaffected. Do not let the input fall below the output while the output is up.

## Efficiency estimates (48V input, main rail)

| Output | 0.5A | 1A | 2A |
|---|---|---|---|
| 31V | 97% | 96% | 95% |
| 12V | 95% | 94% | 91% |
| 5V | 89% | 88% | 84% |
| 3.3V | 86% | 84% | 78% |
| 1.5V | 74% | 72% | 64% |

Rev H/J use a 68µH inductor (125mΩ), which costs ≈ 0.3W at 2A compared with the earlier 33µH part. U1 junction rise at 2A is roughly 45–65°C depending on the setting; check temperatures under sustained full load.

## Protection

| Setting | Trip resistor (J4) | Trip voltage | Margin |
|---|---|---|---|
| 1.5V | 274k | 1.69V | +13% |
| 1.8V | 154k | 2.05V | +14% |
| 2.5V | 78.7k | 2.82V | +13% |
| 3.3V | 49.9k | 3.73V | +13% |
| 5.0V | 28k | 5.67V | +13% |
| 12V | 10k | 13.6V | +14% |
| 31V | 3.65k | 35.2V | +13% |

Trip = 1.24V × (1 + 100k / Rtrip), TLV431B reference, 1nF filter on the sense node.

- J3 and J4 shunts must sit on the same row. No J3 shunt → output defaults to 1.0V; no J4 shunt → crowbar fires at power-up. Both fail safe.
- On overvoltage the BT151 SCR shorts the output and latches; the LMR38020 sits in hiccup. If U1's high-side switch fails short, the SCR shorts 48V through L1 and F1 clears.
- Crowbar and PG pull-up run from VAUX (12V zener supply from VIN), so they never see the 31V output. The PGOOD pin is rated 20V max.
- Fuse-blown indicator: while VIN is present, Q4 shorts D6. When F1 opens, VIN collapses, Q4 turns off and D6 (yellow) lights at ≈ 1.4mA from VIN_RAW. It stays off with no input, and after a crowbar trip that does not blow the fuse.
- Reset after a trip: remove input power. Change J3/J4 shunts only with power off.

## Connections

| Item | Detail |
|---|---|
| J1 input | 2-way 5.08mm screw terminal, +48V / GND (left edge) |
| J2 main output | 2-way 5.08mm screw terminal, VOUT / GND (right edge) |
| J6 5V aux | Solder pads, 5.08mm-compatible spacing, left edge |
| J3 / J4 | 2 × 7 2.54mm headers, one shunt each, same row |
| Indicators | Blue: fused input present. Red: main output in regulation. Yellow: fuse blown |
| Test points | TP1 PG, TP2 SW, TP3 SCR gate, TP4 VOUT, TP5 GND |
