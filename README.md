# Battery Backup Calculator

A battery backup time and sizing calculator for inverter/UPS systems by **Sumant Kumar**, Electrical Engineer working in electrical maintenance and facility operations. It calculates required battery capacity (Ah), expected backup hours, number of batteries, and charging time.

## Why Battery Sizing Matters

Undersized batteries run out during power cuts and get deep-discharged, which shortens their life. Oversized banks waste money and space. Correct sizing balances load, backup time, inverter efficiency, and depth of discharge (DoD) — especially important for homes, offices, control rooms, and facility backup systems in India.

## Formulas

```
Required Ah  = (Load W x Backup hours) / (Battery voltage
               x Inverter efficiency x Depth of discharge)

Backup hours = (Battery Ah x Voltage x Efficiency x DoD) / Load W

Charging time = Battery Ah / (Charging current x Charging efficiency)
```

Typical values:

| Parameter | Lead-acid | Lithium (LiFePO4) |
|---|---|---|
| Depth of discharge | 50% | 80% |
| Inverter efficiency | 85% | 85% |
| Common sizes | 80-220 Ah | 50-200 Ah |

## How to Run

Requires Python 3. No external packages are needed.

```bash
python battery_backup_calculator.py
```

Example: 400 W load, 4 hours backup, 12V lead-acid system:
Required Ah = (400 x 4) / (12 x 0.85 x 0.5) ≈ 314 Ah — so a single small battery is not enough; use a 24V system (2 batteries in series) with about 157 Ah, i.e. a standard 180 Ah set, or reduce backup load. The calculator suggests the next standard battery size and expected backup.

## Practical Tips

- Keep lead-acid depth of discharge at or below 50% for longer life.
- Check electrolyte level and specific gravity regularly; keep terminals clean and tight.
- Batteries in series should be of the same Ah, age, and make.
- Size the inverter VA rating separately: VA = Load W / power factor, with margin for motor starting.
- Actual backup reduces as batteries age and in cold weather.

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India. See also my [Electrical Maintenance Toolkit](https://github.com/sumant-kumar-eee/electrical-maintenance-toolkit) and [Solar Rooftop Calculator](https://github.com/sumant-kumar-eee/solar-rooftop-calculator).

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE).
