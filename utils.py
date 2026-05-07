"""Utility functions for physics calculator: units, formatting, steps."""

import math
from formulas import physics_library

# === EXPANDED UNIT CONVERSION FACTORS ===
CONVERSION_FACTORS = {
    # === EXISTING UNITS (KEEP ALL) ===
    'km/h': 1 / 3.6,
    'g': 0.001,
    'lb': 0.453592,
    'mV': 0.001,
    'kV': 1000,
    'mA': 0.001,
    'kΩ': 1000,
    'MΩ': 1e6,
    'cm': 0.01,
    'ft': 0.3048,
    'nm': 1e-9,
    'mm': 0.001,
    'kHz': 1000,
    'ms': 0.001,
    'min': 60,
    'g-force': 9.80665,
    'kVA': 1000,    # Kilovolt-amps
    'kVAR': 1000,   # Kilovars
    'VA': 1,        # Volt-amps
    'μA': 1e-6,     # Microamps

    # === NEW ELECTRICAL UNITS ===
    'μF': 1e-6,      # Microfarads
    'nF': 1e-9,      # Nanofarads
    'pF': 1e-12,     # Picofarads
    'μC': 1e-6,      # Microcoulombs
    'mC': 0.001,     # Millicoulombs
    'h': 3600,       # Hours
    'kWh': 3.6e6,    # Kilowatt-hours
    'μΩ·m': 1e-6,    # Micro-ohm meters
    'mm²': 1e-6,     # Square millimeters
    'μH': 1e-6,      # Microhenries
    'μs': 1e-6       # Microseconds
}

def normalize(val, unit):
    """Convert input value to SI units."""
    if unit == 'deg':
        return math.radians(float(val))
    factor = CONVERSION_FACTORS.get(unit, 1.0)
    return float(val) * factor

def denormalize(val, unit):
    """Convert SI value back to display units."""
    if unit == 'deg':
        return math.degrees(val)
    factor = CONVERSION_FACTORS.get(unit, 1.0)
    return val / factor if factor != 1.0 else val

def format_value(val, decimals=3):
    """Format value for display with proper scientific notation."""
    if abs(val) == 0:
        return "0"

    if abs(val) < 0.001 or abs(val) > 10000:
        formatted = f"{val:.{decimals - 1}e}"
        mantissa, exponent = formatted.split('e')
        exp_val = int(exponent)
        exp_sign = '⁻' if exp_val < 0 else ''
        exp_abs = abs(exp_val)
        superscript_map = '⁰¹²³⁴⁵⁶⁷⁸⁹'
        superscript = ''.join(superscript_map[int(d)] for d in str(exp_abs))
        return f"{mantissa} × 10<span style='font-size:0.7em;vertical-align:super'>{exp_sign}{superscript}</span>"

    return f"{float(val):.{decimals}g}"

def generate_detailed_steps(fid, target, v_normalized, v_display, units, res_normalized, res_display):
    """Generate detailed, educational step-by-step solution."""
    steps = []
    step_num = 1

    # Step 1: Identify formula
    formula_eq = next((f['equation'] for cat in physics_library.values() for f in cat if f['id'] == fid), "Formula")
    steps.append(f"Step {step_num}: Use the formula: <strong>{formula_eq}</strong>")
    step_num += 1

    # === CIRCUIT-SPECIFIC STEPS ===
    if fid == 'ohms_law':
        if target == 'V':
            steps.append(f"Step {step_num}: V = {format_value(v_display['I'])} × {format_value(v_display['R'])}")
            step_num += 1
            steps.append(f"Step {step_num}: V = <strong>{format_value(res_display)}</strong> {units[target]}")
        elif target == 'I':
            steps.append(f"Step {step_num}: I = {format_value(v_display['V'])} ÷ {format_value(v_display['R'])}")
            step_num += 1
            steps.append(f"Step {step_num}: I = <strong>{format_value(res_display)}</strong> {units[target]}")

    elif fid == 'power_vi':
        if target == 'P':
            steps.append(f"Step {step_num}: P = {format_value(v_display['V'])} × {format_value(v_display['I'])}")
            step_num += 1
            steps.append(f"Step {step_num}: P = <strong>{format_value(res_display)}</strong> {units[target]}")

    elif fid == 'series_resistors':
        if target == 'R_total':
            steps.append(f"Step {step_num}: R<sub>total</sub> = {format_value(v_display['R1'])} + {format_value(v_display['R2'])} + {format_value(v_display['R3'])}")
            step_num += 1
            steps.append(f"Step {step_num}: R<sub>total</sub> = <strong>{format_value(res_display)}</strong> {units[target]}")

    elif fid == 'parallel_resistors':
        if target == 'R_total':
            recip1 = 1/v_normalized['R1']
            recip2 = 1/v_normalized['R2']
            recip3 = 1/v_normalized['R3']
            steps.append(f"Step {step_num}: 1/R<sub>total</sub> = 1/{format_value(v_display['R1'])} + 1/{format_value(v_display['R2'])} + 1/{format_value(v_display['R3'])}")
            step_num += 1
            steps.append(f"Step {step_num}: 1/R<sub>total</sub> = {format_value(recip1,2)} + {format_value(recip2,2)} + {format_value(recip3,2)}")
            step_num += 1
            steps.append(f"Step {step_num}: R<sub>total</sub> = <strong>{format_value(res_display)}</strong> {units[target]}")

    elif fid == 'cap_reactance':
        if target == 'Xc':
            denom = 2 * math.pi * v_normalized['f'] * v_normalized['C']
            steps.append(f"Step {step_num}: X<sub>C</sub> = 1 / (2π × {format_value(v_display['f'])} × {format_value(v_display['C'])})")
            step_num += 1
            steps.append(f"Step {step_num}: X<sub>C</sub> = <strong>{format_value(res_display)}</strong> {units[target]}")

    elif fid == 'rc_time_constant':
        if target == 'tau':
            steps.append(f"Step {step_num}: τ = {format_value(v_display['R'])} × {format_value(v_display['C'])}")
            step_num += 1
            steps.append(f"Step {step_num}: τ = <strong>{format_value(res_display)}</strong> {units[target]}")

    # === GENERIC FALLBACK ===
    else:
        steps.append(f"Step {step_num}: Substitute known values to solve for <strong>{target}</strong>")
        step_num += 1
        steps.append(f"Step {step_num}: <strong>Result: {format_value(res_display)} {units[target]}</strong>")

    return steps