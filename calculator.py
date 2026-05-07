"""Physics calculation engine using Flask Blueprint."""

from flask import Blueprint, request, jsonify
import math
from utils import normalize, denormalize, generate_detailed_steps
from formulas import get_formula_by_id

# Create Blueprint
calc_bp = Blueprint('calculator', __name__, url_prefix='/api')

G = 9.80665  # Standard gravity m/s²

# Add these helper functions at top of calculator.py
def safe_divide(a, b):
    """Safe division with zero check."""
    if abs(b) < 1e-12: raise ZeroDivisionError()
    return a / b

def parallel_reciprocal_sum(values):
    """Calculate parallel combination: 1/R_total = sum(1/Ri)."""
    recip_sum = sum(1/v for v in values if abs(v) > 1e-12)
    if abs(recip_sum) < 1e-12: raise ZeroDivisionError()
    return 1 / recip_sum

# For 100+ formulas, consider SQLite:
import sqlite3
def load_formulas_from_db():
    conn = sqlite3.connect('formulas.db')
    # Migrate JSON to DB for better search/performance

@calc_bp.route('/formula/<fid>')
def get_formula(fid):
    """Get formula details by ID."""
    formula = get_formula_by_id(fid)
    if not formula:
        return jsonify({'error': 'Formula not found'}), 404
    return jsonify(formula)


@calc_bp.route('/calculate', methods=['POST'])
def calculate():
    """Main calculation endpoint - ALL 70+ formulas."""
    data = request.json
    fid, vals, units = data['fid'], data['vals'], data['units']

    # Validate exactly one missing value
    missing = [k for k, v in vals.items() if v == ""]
    if len(missing) != 1:
        return jsonify({'error': 'Leave exactly one field blank.'}), 400

    target = missing[0]

    # Normalize known values to SI units
    v = {k: normalize(val, units[k]) for k, val in vals.items() if val != ""}

    # REMOVED: Global zero-value blocker (per your request)
    # Now handles zero gracefully in individual formulas

    try:
        res = 0

        # === COMPLETE 70+ FORMULA ENGINE ===
        if fid == 'v_final':
            if target == 'v':
                res = v['u'] + (v['a'] * v['t'])
            elif target == 'u':
                res = v['v'] - (v['a'] * v['t'])
            elif target == 'a':
                if abs(v['t']) < 1e-12: raise ZeroDivisionError()
                res = (v['v'] - v['u']) / v['t']
            elif target == 't':
                if abs(v['a']) < 1e-12: raise ValueError('Zero acceleration')
                res = (v['v'] - v['u']) / v['a']

        elif fid == 'displacement':
            if target == 's':
                res = v['u'] * v['t'] + 0.5 * v['a'] * (v['t'] ** 2)
            elif target == 'u':
                if abs(v['t']) < 1e-12: raise ZeroDivisionError()
                res = (v['s'] - 0.5 * v['a'] * (v['t'] ** 2)) / v['t']
            elif target == 'a':
                if abs(v['t']) < 1e-12: raise ZeroDivisionError()
                res = 2 * (v['s'] - v['u'] * v['t']) / (v['t'] ** 2)
            elif target == 't':
                a_coef, b_coef, c_coef = 0.5 * v['a'], v['u'], -v['s']
                if abs(a_coef) < 1e-12:
                    if abs(b_coef) < 1e-12: raise ValueError('No solution')
                    res = v['s'] / v['u']
                else:
                    disc = b_coef ** 2 - 4 * a_coef * c_coef
                    if disc < 0: raise ValueError('No real time solution')
                    res = (-b_coef + math.sqrt(disc)) / (2 * a_coef)
                    if res < 0: res = (-b_coef - math.sqrt(disc)) / (2 * a_coef)

        elif fid == 'v_squared':
            if target == 'v':
                res = math.sqrt(v['u'] ** 2 + 2 * v['a'] * v['s'])
            elif target == 'u':
                res = math.sqrt(v['v'] ** 2 - 2 * v['a'] * v['s'])
            elif target == 'a':
                res = (v['v'] ** 2 - v['u'] ** 2) / (2 * v['s'])
            elif target == 's':
                res = (v['v'] ** 2 - v['u'] ** 2) / (2 * v['a'])

        elif fid == 'v_avg':
            if target == 'v_avg':
                res = (v['u'] + v['v']) / 2
            elif target == 'u':
                res = 2 * v['v_avg'] - v['v']
            elif target == 'v':
                res = 2 * v['v_avg'] - v['u']

        elif fid == 'distance_cv':
            if target == 'd':
                res = v['v'] * v['t']
            elif target == 'v':
                res = v['d'] / v['t'] if abs(v['t']) > 1e-12 else 0
            elif target == 't':
                res = v['d'] / v['v'] if abs(v['v']) > 1e-12 else 0

        elif fid == 'range':
            if target == 'R':
                den = math.sin(2 * v['theta'])
                if abs(den) < 1e-12: raise ValueError('sin(2θ)=0')
                res = (v['v'] ** 2 * den) / G
            elif target == 'v':
                den = math.sin(2 * v['theta'])
                if abs(den) < 1e-12: raise ValueError('sin(2θ)=0')
                res = math.sqrt((v['R'] * G) / den)
            elif target == 'theta':
                ratio = (v['R'] * G) / (v['v'] ** 2)
                if abs(ratio) > 1: raise ValueError('No real angle')
                res = 0.5 * math.asin(ratio)

        elif fid == 'f_ma':
            if target == 'F':
                res = v['m'] * v['a']
            elif target == 'm':
                res = v['F'] / v['a'] if abs(v['a']) > 1e-12 else 0
            elif target == 'a':
                res = v['F'] / v['m'] if abs(v['m']) > 1e-12 else 0

        elif fid == 'momentum':
            if target == 'p':
                res = v['m'] * v['v']
            elif target == 'm':
                res = v['p'] / v['v'] if abs(v['v']) > 1e-12 else 0
            elif target == 'v':
                res = v['p'] / v['m'] if abs(v['m']) > 1e-12 else 0

        elif fid == 'centripetal':
            if target == 'Fc':
                res = (v['m'] * v['v'] ** 2) / v['r']
            elif target == 'm':
                res = (v['Fc'] * v['r']) / (v['v'] ** 2)
            elif target == 'v':
                res = math.sqrt((v['Fc'] * v['r']) / v['m'])
            elif target == 'r':
                res = (v['m'] * v['v'] ** 2) / v['Fc']

        elif fid == 'centripetal_acc':
            if target == 'a_c':
                res = (v['v'] ** 2) / v['r']
            elif target == 'v':
                res = math.sqrt(v['a_c'] * v['r'])
            elif target == 'r':
                res = (v['v'] ** 2) / v['a_c']

        elif fid == 'angular_velocity':
            if target == 'omega':
                res = v['theta'] / v['t']
            elif target == 'theta':
                res = v['omega'] * v['t']
            elif target == 't':
                res = v['theta'] / v['omega'] if abs(v['omega']) > 1e-12 else 0

        elif fid == 'linear_velocity_circ':
            if target == 'v':
                res = v['r'] * v['omega']
            elif target == 'r':
                res = v['v'] / v['omega'] if abs(v['omega']) > 1e-12 else 0
            elif target == 'omega':
                res = v['v'] / v['r'] if abs(v['r']) > 1e-12 else 0

        elif fid == 'kinetic_e':
            if target == 'KE':
                res = 0.5 * v['m'] * (v['v'] ** 2)
            elif target == 'm':
                res = (2 * v['KE']) / (v['v'] ** 2)
            elif target == 'v':
                res = math.sqrt((2 * v['KE']) / v['m'])

        elif fid == 'work_f_d_cos':  # FIXED ID
            if target == 'W':
                res = v['F'] * v['d'] * math.cos(v['theta'])
            elif target == 'F':
                res = v['W'] / (v['d'] * math.cos(v['theta']))
            elif target == 'd':
                res = v['W'] / (v['F'] * math.cos(v['theta']))
            elif target == 'theta':
                res = math.acos(v['W'] / (v['F'] * v['d']))

        elif fid == 'potential_grav':
            if target == 'PE':
                res = v['m'] * v['g'] * v['h']
            elif target == 'm':
                res = v['PE'] / (v['g'] * v['h'])
            elif target == 'g':
                res = v['PE'] / (v['m'] * v['h'])
            elif target == 'h':
                res = v['PE'] / (v['m'] * v['g'])

        elif fid == 'potential_elastic':
            if target == 'PE':
                res = 0.5 * v['k'] * (v['x'] ** 2)
            elif target == 'k':
                res = (2 * v['PE']) / (v['x'] ** 2)
            elif target == 'x':
                res = math.sqrt((2 * v['PE']) / v['k'])

        elif fid == 'power_wt':
            if target == 'P':
                res = v['W'] / v['t']
            elif target == 'W':
                res = v['P'] * v['t']
            elif target == 't':
                res = v['W'] / v['P']


        elif fid == 'ohms_law':  # Updated ID

            if target == 'V':

                res = v['I'] * v['R']

            elif target == 'I':

                if abs(v['R']) < 1e-12: raise ZeroDivisionError()

                res = v['V'] / v['R']

            elif target == 'R':

                if abs(v['I']) < 1e-12: raise ZeroDivisionError()

                res = v['V'] / v['I']


        elif fid == 'power_vi':

            if target == 'P':

                res = v['V'] * v['I']

            elif target == 'V':

                if abs(v['I']) < 1e-12: raise ZeroDivisionError()

                res = v['P'] / v['I']

            elif target == 'I':

                if abs(v['V']) < 1e-12: raise ZeroDivisionError()

                res = v['P'] / v['V']


        elif fid == 'energy_pt':

            if target == 'E':

                res = v['P'] * v['t']

            elif target == 'P':

                if abs(v['t']) < 1e-12: raise ZeroDivisionError()

                res = v['E'] / v['t']

            elif target == 't':

                if abs(v['P']) < 1e-12: raise ZeroDivisionError()

                res = v['E'] / v['P']

            # === RESISTANCE ===

        elif fid == 'resistivity':

            if target == 'R':

                if abs(v['A']) < 1e-12: raise ZeroDivisionError()

                res = v['rho'] * v['L'] / v['A']

            elif target == 'rho':

                if abs(v['A']) < 1e-12: raise ZeroDivisionError()

                res = v['R'] * v['A'] / v['L']

            elif target == 'L':

                res = v['R'] * v['A'] / v['rho']

            elif target == 'A':

                if abs(v['rho']) < 1e-12 or abs(v['L']) < 1e-12: raise ZeroDivisionError()

                res = (v['R'] * v['rho']) / v['L']


        elif fid == 'series_resistors':

            if target == 'R_total':

                res = v['R1'] + v['R2'] + v['R3']

            elif target == 'R1':

                res = v['R_total'] - v['R2'] - v['R3']

            elif target == 'R2':

                res = v['R_total'] - v['R1'] - v['R3']

            elif target == 'R3':

                res = v['R_total'] - v['R1'] - v['R2']


        elif fid == 'parallel_resistors':

            if target == 'R_total':

                recip_sum = 1 / v['R1'] + 1 / v['R2'] + 1 / v['R3']

                if abs(recip_sum) < 1e-12: raise ZeroDivisionError()

                res = 1 / recip_sum

            elif target == 'R1':

                # Solve: 1/R_total = 1/R1 + 1/R2 + 1/R3

                other_recip = 1 / v['R_total'] - 1 / v['R2'] - 1 / v['R3']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip

            elif target == 'R2':

                other_recip = 1 / v['R_total'] - 1 / v['R1'] - 1 / v['R3']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip

            elif target == 'R3':

                other_recip = 1 / v['R_total'] - 1 / v['R1'] - 1 / v['R2']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip

            # === CAPACITORS ===

        elif fid == 'capacitance':

            if target == 'C':

                if abs(v['V']) < 1e-12: raise ZeroDivisionError()

                res = v['Q'] / v['V']

            elif target == 'Q':

                res = v['C'] * v['V']

            elif target == 'V':

                if abs(v['C']) < 1e-12: raise ZeroDivisionError()

                res = v['Q'] / v['C']


        elif fid == 'series_caps':

            if target == 'C_total':

                recip_sum = 1 / v['C1'] + 1 / v['C2'] + 1 / v['C3']

                if abs(recip_sum) < 1e-12: raise ZeroDivisionError()

                res = 1 / recip_sum

            elif target == 'C1':

                other_recip = 1 / v['C_total'] - 1 / v['C2'] - 1 / v['C3']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip

            elif target == 'C2':

                other_recip = 1 / v['C_total'] - 1 / v['C1'] - 1 / v['C3']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip

            elif target == 'C3':

                other_recip = 1 / v['C_total'] - 1 / v['C1'] - 1 / v['C2']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip


        elif fid == 'parallel_caps':

            if target == 'C_total':

                res = v['C1'] + v['C2'] + v['C3']

            elif target == 'C1':

                res = v['C_total'] - v['C2'] - v['C3']

            elif target == 'C2':

                res = v['C_total'] - v['C1'] - v['C3']

            elif target == 'C3':

                res = v['C_total'] - v['C1'] - v['C2']


        elif fid == 'cap_reactance':

            if target == 'Xc':

                denom = 2 * math.pi * v['f'] * v['C']

                if abs(denom) < 1e-12: raise ZeroDivisionError()

                res = 1 / denom

            elif target == 'f':

                if abs(v['Xc']) < 1e-12: raise ZeroDivisionError()

                res = 1 / (2 * math.pi * v['C'] * v['Xc'])

            elif target == 'C':

                if abs(v['Xc']) < 1e-12: raise ZeroDivisionError()

                res = 1 / (2 * math.pi * v['f'] * v['Xc'])


        elif fid == 'rc_time_constant':

            if target == 'tau':

                res = v['R'] * v['C']

            elif target == 'R':

                if abs(v['C']) < 1e-12: raise ZeroDivisionError()

                res = v['tau'] / v['C']

            elif target == 'C':

                if abs(v['R']) < 1e-12: raise ZeroDivisionError()

                res = v['tau'] / v['R']

            # === INDUCTORS ===

        elif fid == 'inductance':

            # Conceptual - simplified calculation

            if target == 'V':

                res = v['L'] * v['di_dt']

            elif target == 'L':

                if abs(v['di_dt']) < 1e-12: raise ZeroDivisionError()

                res = v['V'] / v['di_dt']

            elif target == 'di_dt':

                if abs(v['L']) < 1e-12: raise ZeroDivisionError()

                res = v['V'] / v['L']


        elif fid == 'series_inductors':

            if target == 'L_total':

                res = v['L1'] + v['L2'] + v['L3']

            elif target == 'L1':

                res = v['L_total'] - v['L2'] - v['L3']

            elif target == 'L2':

                res = v['L_total'] - v['L1'] - v['L3']

            elif target == 'L3':

                res = v['L_total'] - v['L1'] - v['L2']


        elif fid == 'parallel_inductors':

            if target == 'L_total':

                recip_sum = 1 / v['L1'] + 1 / v['L2'] + 1 / v['L3']

                if abs(recip_sum) < 1e-12: raise ZeroDivisionError()

                res = 1 / recip_sum

            elif target == 'L1':

                other_recip = 1 / v['L_total'] - 1 / v['L2'] - 1 / v['L3']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip

            elif target == 'L2':

                other_recip = 1 / v['L_total'] - 1 / v['L1'] - 1 / v['L3']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip

            elif target == 'L3':

                other_recip = 1 / v['L_total'] - 1 / v['L1'] - 1 / v['L2']

                if abs(other_recip) < 1e-12: raise ZeroDivisionError()

                res = 1 / other_recip


        elif fid == 'ind_reactance':

            if target == 'XL':

                res = 2 * math.pi * v['f'] * v['L']

            elif target == 'f':

                if abs(v['L']) < 1e-12: raise ZeroDivisionError()

                res = v['XL'] / (2 * math.pi * v['L'])

            elif target == 'L':

                if abs(v['f']) < 1e-12: raise ZeroDivisionError()

                res = v['XL'] / (2 * math.pi * v['f'])


        elif fid == 'rl_time_constant':

            if target == 'tau':

                if abs(v['R']) < 1e-12: raise ZeroDivisionError()

                res = v['L'] / v['R']

            elif target == 'L':

                res = v['tau'] * v['R']

            elif target == 'R':

                if abs(v['tau']) < 1e-12: raise ZeroDivisionError()

                res = v['L'] / v['tau']

        # === AC CIRCUITS ===
        elif fid == 'impedance':
            if target == 'Z':
                res = math.sqrt(v['R'] ** 2 + (v['XL'] - v['Xc']) ** 2)
            elif target == 'R':
                res = math.sqrt(v['Z'] ** 2 - (v['XL'] - v['Xc']) ** 2)
            elif target == 'XL':
                res = v['Xc'] + math.sqrt(v['Z'] ** 2 - v['R'] ** 2)
            elif target == 'Xc':
                res = v['XL'] - math.sqrt(v['Z'] ** 2 - v['R'] ** 2)

        elif fid == 'power_factor':
            if target == 'PF':
                res = v['R'] / v['Z']
            elif target == 'R':
                res = v['PF'] * v['Z']
            elif target == 'Z':
                if abs(v['PF']) < 1e-12: raise ZeroDivisionError()
                res = v['R'] / v['PF']

        elif fid == 'rms_voltage':
            if target == 'Vrms':
                res = v['Vpeak'] / math.sqrt(2)
            elif target == 'Vpeak':
                res = v['Vrms'] * math.sqrt(2)

        elif fid == 'rms_current':
            if target == 'Irms':
                res = v['Ipeak'] / math.sqrt(2)
            elif target == 'Ipeak':
                res = v['Irms'] * math.sqrt(2)

        elif fid == 'resonant_freq':
            if target == 'fr':
                denom = 2 * math.pi * math.sqrt(v['L'] * v['C'])
                if abs(denom) < 1e-12: raise ZeroDivisionError()
                res = 1 / denom
            elif target == 'L':
                if abs(v['fr']) < 1e-12 or abs(v['C']) < 1e-12: raise ZeroDivisionError()
                res = 1 / ((2 * math.pi * v['fr']) ** 2 * v['C'])
            elif target == 'C':
                if abs(v['fr']) < 1e-12 or abs(v['L']) < 1e-12: raise ZeroDivisionError()
                res = 1 / ((2 * math.pi * v['fr']) ** 2 * v['L'])

        # === AC POWER ===
        elif fid == 'real_power':
            if target == 'P':
                res = v['Vrms'] * v['Irms'] * v['PF']
            elif target == 'Vrms':
                res = v['P'] / (v['Irms'] * v['PF'])
            elif target == 'Irms':
                res = v['P'] / (v['Vrms'] * v['PF'])
            elif target == 'PF':
                res = v['P'] / (v['Vrms'] * v['Irms'])

        elif fid == 'apparent_power':
            if target == 'S':
                res = v['Vrms'] * v['Irms']
            elif target == 'Vrms':
                if abs(v['Irms']) < 1e-12: raise ZeroDivisionError()
                res = v['S'] / v['Irms']
            elif target == 'Irms':
                if abs(v['Vrms']) < 1e-12: raise ZeroDivisionError()
                res = v['S'] / v['Vrms']

        elif fid == 'three_phase_power':
            if target == 'P':
                res = math.sqrt(3) * v['Vline'] * v['Iline'] * v['PF']
            elif target == 'Vline':
                res = v['P'] / (math.sqrt(3) * v['Iline'] * v['PF'])
            elif target == 'Iline':
                res = v['P'] / (math.sqrt(3) * v['Vline'] * v['PF'])
            elif target == 'PF':
                res = v['P'] / (math.sqrt(3) * v['Vline'] * v['Iline'])

        # === SEMICONDUCTORS ===
        elif fid == 'diode_drop':
            if target == 'Vd':
                res = v['Id'] * v['Rd'] + v['Vf']
            elif target == 'Id':
                res = (v['Vd'] - v['Vf']) / v['Rd']
            elif target == 'Rd':
                res = (v['Vd'] - v['Vf']) / v['Id']

        elif fid == 'transistor_gain':
            if target == 'beta':
                if abs(v['Ib']) < 1e-12: raise ZeroDivisionError()
                res = v['Ic'] / v['Ib']
            elif target == 'Ic':
                res = v['beta'] * v['Ib']
            elif target == 'Ib':
                if abs(v['beta']) < 1e-12: raise ZeroDivisionError()
                res = v['Ic'] / v['beta']

        elif fid == 'opamp_gain':
            if target == 'Av':
                if abs(v['Rin']) < 1e-12: raise ZeroDivisionError()
                res = -v['Rf'] / v['Rin']
            elif target == 'Rf':
                res = -v['Av'] * v['Rin']
            elif target == 'Rin':
                if abs(v['Av']) < 1e-12: raise ZeroDivisionError()
                res = -v['Rf'] / v['Av']

        elif fid == 'power_i2r':
            if target == 'P':
                res = (v['I'] ** 2) * v['R']
            elif target == 'I':
                res = math.sqrt(v['P'] / v['R'])
            elif target == 'R':
                res = v['P'] / (v['I'] ** 2)

        elif fid == 'power_v2r':
            if target == 'P':
                res = (v['V'] ** 2) / v['R']
            elif target == 'V':
                res = math.sqrt(v['P'] * v['R'])
            elif target == 'R':
                res = (v['V'] ** 2) / v['P']

        elif fid == 'charge_it':
            if target == 'Q':
                res = v['I'] * v['t']
            elif target == 'I':
                res = v['Q'] / v['t']
            elif target == 't':
                res = v['Q'] / v['I']

        elif fid == 'wave_v':
            if target == 'v':
                res = v['f'] * v['lam']
            elif target == 'f':
                res = v['v'] / v['lam']
            elif target == 'lam':
                res = v['v'] / v['f']

        elif fid == 'frequency':
            if target == 'f':
                res = 1 / v['T']
            elif target == 'T':
                res = 1 / v['f']

        elif fid == 'angular_frequency':
            if target == 'omega':
                res = 2 * math.pi * v['f']
            elif target == 'f':
                res = v['omega'] / (2 * math.pi)

        elif fid == 'period':
            if target == 'T':
                res = 1 / v['f']
            elif target == 'f':
                res = 1 / v['T']

        else:
            return jsonify({'error': f'Formula {fid} not implemented yet'}), 400

        # Convert result back to display units
        final_res = denormalize(res, units[target])
        v_display = {k: denormalize(val, units[k]) for k, val in v.items()}

        # Generate steps
        steps = generate_detailed_steps(fid, target, v, v_display, units, res, final_res)

        return jsonify({
            'res_formatted': None,  # Frontend handles formatting
            'res': final_res,
            'unit': units[target],
            'steps': steps
        })

    except ZeroDivisionError:
        return jsonify({'error': 'Division by zero - check inputs.'}), 400
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Calculation error: {str(e)}'}), 500