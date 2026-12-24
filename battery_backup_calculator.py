"""
Battery Backup Calculator (Inverter / UPS)
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Calculates:
- Required battery capacity (Ah) for a desired backup time
- Backup time (hours) from an existing battery
- Number of 12V batteries for a given system voltage
- Approximate charging time

Formulas:
    Required Ah = (Load W x Backup hours) / (Battery voltage
                  x Inverter efficiency x Depth of discharge)
    Backup hours = (Battery Ah x Voltage x Efficiency x DoD) / Load W

Typical values: inverter efficiency 0.85, depth of discharge 0.5
for lead-acid (longer life), 0.8 for lithium (LiFePO4).
"""

import math


def required_battery_ah(load_w, backup_hours, battery_voltage=12,
                        inverter_efficiency=0.85, depth_of_discharge=0.5):
    """Battery capacity (Ah) needed for the desired backup."""
    energy_wh = load_w * backup_hours
    return energy_wh / (battery_voltage * inverter_efficiency
                        * depth_of_discharge)


def backup_hours(battery_ah, battery_voltage, load_w,
                 inverter_efficiency=0.85, depth_of_discharge=0.5):
    """Backup time in hours from an existing battery bank."""
    usable_wh = (battery_ah * battery_voltage * inverter_efficiency
                 * depth_of_discharge)
    return usable_wh / load_w


def number_of_batteries(system_voltage, battery_voltage=12):
    """12V batteries in series for the inverter system voltage."""
    return math.ceil(system_voltage / battery_voltage)


def charging_time_hours(battery_ah, charging_current_a,
                        charging_efficiency=0.85):
    """Approximate time to fully charge a discharged battery."""
    return battery_ah / (charging_current_a * charging_efficiency)


def main():
    print("=== Battery Backup Calculator ===")
    load_w = float(input("Total backup load (W): "))
    desired_hours = float(input("Desired backup time (hours): "))
    system_voltage = float(input("Inverter system voltage (12/24/48) [12]: ")
                           or 12)
    battery_type = input("Battery type: lead-acid or lithium [lead-acid]: ")
    dod = 0.8 if battery_type.strip().lower() == "lithium" else 0.5

    required_ah = required_battery_ah(load_w, desired_hours,
                                      system_voltage,
                                      depth_of_discharge=dod)
    batteries = number_of_batteries(system_voltage)
    # Suggest next common battery size
    standard_sizes = [40, 80, 100, 120, 150, 180, 200, 220]
    suggested = next((s for s in standard_sizes if s >= required_ah), None)

    print(f"\nRequired battery capacity: {required_ah:.1f} Ah "
          f"at {system_voltage:.0f}V")
    if suggested:
        print(f"Suggested standard battery: {suggested} Ah")
        actual = backup_hours(suggested, system_voltage, load_w,
                              depth_of_discharge=dod)
        print(f"Expected backup with {suggested} Ah: {actual:.1f} hours")
        print(f"Approx. charging time at 15A: "
              f"{charging_time_hours(suggested, 15):.1f} hours")
    print(f"Number of 12V batteries in series: {batteries}")
    print("Note: Actual backup depends on battery age, temperature, "
          "and load variation. Keep lead-acid DoD at or below 50% "
          "for longer battery life.")


if __name__ == "__main__":
    main()
