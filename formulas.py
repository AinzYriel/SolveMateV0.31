# --- FULL PHYSICS LIBRARY (70+ Formulas from Old Project) ---
physics_library = {
    'Kinematics': [
        {
            'id': 'v_final',
            'title': "Final Velocity",
            'equation': "v = u + at",
            'desc': "Final velocity with constant acceleration.",
            'when_to_use': "Know initial speed, acceleration, and time.",
            'example': "Car from 0 to 60 mph in 8 seconds.",
            'vars': [
                {'name': 'v', 'label': 'Final Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 'u', 'label': 'Initial Velocity', 'symbol': 'u', 'units': ['m/s', 'km/h']},
                {'name': 'a', 'label': 'Acceleration', 'symbol': 'a', 'units': ['m/s²', 'g-force']},
                {'name': 't', 'label': 'Time', 'symbol': 't', 'units': ['s', 'min']}
            ]
        },
        {
            'id': 'displacement',
            'title': "Displacement",
            'equation': "s = ut + ½at²",
            'desc': "Distance traveled with constant acceleration.",
            'when_to_use': "Find total distance with changing speed.",
            'example': "How far does a ball fall in 3 seconds?",
            'vars': [
                {'name': 's', 'label': 'Displacement', 'symbol': 's', 'units': ['m', 'km', 'ft', 'cm']},
                {'name': 'u', 'label': 'Initial Velocity', 'symbol': 'u', 'units': ['m/s', 'km/h']},
                {'name': 'a', 'label': 'Acceleration', 'symbol': 'a', 'units': ['m/s²', 'g-force']},
                {'name': 't', 'label': 'Time', 'symbol': 't', 'units': ['s', 'min']}
            ]
        },
        {
            'id': 'v_squared',
            'title': "Velocity-Displacement",
            'equation': "v² = u² + 2as",
            'desc': "Relates velocity to distance without time.",
            'when_to_use': "No time data available.",
            'example': "Braking distance calculation.",
            'vars': [
                {'name': 'v', 'label': 'Final Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 'u', 'label': 'Initial Velocity', 'symbol': 'u', 'units': ['m/s', 'km/h']},
                {'name': 'a', 'label': 'Acceleration', 'symbol': 'a', 'units': ['m/s²', 'g-force']},
                {'name': 's', 'label': 'Displacement', 'symbol': 's', 'units': ['m', 'km', 'ft', 'cm']}
            ]
        },
        {
            'id': 'v_avg',
            'title': "Average Velocity",
            'equation': "v_avg = (u + v) / 2",
            'desc': "Average speed between initial and final.",
            'when_to_use': "Constant acceleration assumed.",
            'example': "Average speed of decelerating car.",
            'vars': [
                {'name': 'v_avg', 'label': 'Average Velocity', 'symbol': 'v_avg', 'units': ['m/s', 'km/h']},
                {'name': 'u', 'label': 'Initial Velocity', 'symbol': 'u', 'units': ['m/s', 'km/h']},
                {'name': 'v', 'label': 'Final Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']}
            ]
        },
        {
            'id': 'distance_cv',
            'title': "Distance (Constant Velocity)",
            'equation': "d = v × t",
            'desc': "Simple distance at constant speed.",
            'when_to_use': "No acceleration.",
            'example': "How far in 2 hours at 100 km/h?",
            'vars': [
                {'name': 'd', 'label': 'Distance', 'symbol': 'd', 'units': ['m', 'km', 'ft', 'cm']},
                {'name': 'v', 'label': 'Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 't', 'label': 'Time', 'symbol': 't', 'units': ['s', 'min']}
            ]
        },
        {
            'id': 'range',
            'title': "Projectile Range",
            'equation': "R = (v² sin 2θ) / g",
            'desc': "Horizontal distance of projectile.",
            'when_to_use': "Level ground, no air resistance.",
            'example': "Cannonball range at 45°.",
            'vars': [
                {'name': 'R', 'label': 'Range', 'symbol': 'R', 'units': ['m', 'ft']},
                {'name': 'v', 'label': 'Initial Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 'theta', 'label': 'Launch Angle', 'symbol': 'θ', 'units': ['deg', 'rad']}
            ]
        }
    ],
    'Dynamics': [
        {
            'id': 'f_ma',
            'title': "Newton's Second Law",
            'equation': "F = m × a",
            'desc': "Force = mass × acceleration.",
            'when_to_use': "Any motion caused by force.",
            'example': "Force to accelerate 1000kg car.",
            'vars': [
                {'name': 'F', 'label': 'Force', 'symbol': 'F', 'units': ['N', 'kN', 'lbf']},
                {'name': 'm', 'label': 'Mass', 'symbol': 'm', 'units': ['kg', 'g', 'lb']},
                {'name': 'a', 'label': 'Acceleration', 'symbol': 'a', 'units': ['m/s²', 'g-force']}
            ]
        },
        {
            'id': 'momentum',
            'title': "Linear Momentum",
            'equation': "p = m × v",
            'desc': "Quantity of motion.",
            'when_to_use': "Collisions, rockets.",
            'example': "Bullet momentum.",
            'vars': [
                {'name': 'p', 'label': 'Momentum', 'symbol': 'p', 'units': ['kg·m/s']},
                {'name': 'm', 'label': 'Mass', 'symbol': 'm', 'units': ['kg', 'lb']},
                {'name': 'v', 'label': 'Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']}
            ]
        }
    ],
    'Circular Motion': [
        {
            'id': 'centripetal',
            'title': "Centripetal Force",
            'equation': "F_c = (m v²) / r",
            'desc': "Force for circular motion.",
            'when_to_use': "Cars on curves, satellites.",
            'example': "Force keeping car on track.",
            'vars': [
                {'name': 'Fc', 'label': 'Centripetal Force', 'symbol': 'F_c', 'units': ['N']},
                {'name': 'm', 'label': 'Mass', 'symbol': 'm', 'units': ['kg', 'g']},
                {'name': 'v', 'label': 'Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 'r', 'label': 'Radius', 'symbol': 'r', 'units': ['m', 'cm']}
            ]
        },
        {
            'id': 'centripetal_acc',
            'title': "Centripetal Acceleration",
            'equation': "a_c = v² / r",
            'desc': "Acceleration toward center.",
            'when_to_use': "Find acceleration in circles.",
            'example': "Roller coaster at bottom of loop.",
            'vars': [
                {'name': 'a_c', 'label': 'Centripetal Acceleration', 'symbol': 'a_c', 'units': ['m/s²', 'g-force']},
                {'name': 'v', 'label': 'Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 'r', 'label': 'Radius', 'symbol': 'r', 'units': ['m', 'cm']}
            ]
        },
        {
            'id': 'angular_velocity',
            'title': "Angular Velocity",
            'equation': "ω = θ / t",
            'desc': "Rotational speed.",
            'when_to_use': "Spinning objects.",
            'example': "Wheel rotation rate.",
            'vars': [
                {'name': 'omega', 'label': 'Angular Velocity', 'symbol': 'ω', 'units': ['rad/s', 'deg/s']},
                {'name': 'theta', 'label': 'Angle', 'symbol': 'θ', 'units': ['rad', 'deg']},
                {'name': 't', 'label': 'Time', 'symbol': 't', 'units': ['s', 'min']}
            ]
        },
        {
            'id': 'linear_velocity_circ',
            'title': "Linear Velocity (Circular)",
            'equation': "v = r ω",
            'desc': "Tangential speed from rotation.",
            'when_to_use': "Relate linear and angular motion.",
            'example': "Speed at edge of spinning disk.",
            'vars': [
                {'name': 'v', 'label': 'Linear Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 'r', 'label': 'Radius', 'symbol': 'r', 'units': ['m', 'cm']},
                {'name': 'omega', 'label': 'Angular Velocity', 'symbol': 'ω', 'units': ['rad/s', 'deg/s']}
            ]
        }
    ],
    'Work & Energy': [
        {
            'id': 'kinetic_e',
            'title': "Kinetic Energy",
            'equation': "KE = ½ m v²",
            'desc': "Energy of motion.",
            'when_to_use': "Speed from energy, work-energy theorem.",
            'example': "Car crash energy.",
            'vars': [
                {'name': 'KE', 'label': 'Kinetic Energy', 'symbol': 'KE', 'units': ['J', 'kJ', 'cal']},
                {'name': 'm', 'label': 'Mass', 'symbol': 'm', 'units': ['kg', 'g']},
                {'name': 'v', 'label': 'Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']}
            ]
        },
        {
            'id': 'work_f_d_cos',
            'title': "Work (Force × Distance)",
            'equation': "W = F d cos(θ)",
            'desc': "Work done by force at angle.",
            'when_to_use': "Pushing/pulling at angles.",
            'example': "Worker pushing box at 30°.",
            'vars': [
                {'name': 'W', 'label': 'Work', 'symbol': 'W', 'units': ['J', 'kJ', 'ft-lb']},
                {'name': 'F', 'label': 'Force', 'symbol': 'F', 'units': ['N', 'kN', 'lbf']},
                {'name': 'd', 'label': 'Distance', 'symbol': 'd', 'units': ['m', 'cm', 'ft']},
                {'name': 'theta', 'label': 'Angle', 'symbol': 'θ', 'units': ['deg', 'rad']}
            ]
        },
        {
            'id': 'potential_grav',
            'title': "Gravitational PE",
            'equation': "PE = m g h",
            'desc': "Energy from height.",
            'when_to_use': "Falling objects, roller coasters.",
            'example': "Water behind dam.",
            'vars': [
                {'name': 'PE', 'label': 'Potential Energy', 'symbol': 'PE', 'units': ['J', 'kJ']},
                {'name': 'm', 'label': 'Mass', 'symbol': 'm', 'units': ['kg', 'g', 'lb']},
                {'name': 'g', 'label': 'Gravity', 'symbol': 'g', 'units': ['m/s²', 'g-force']},
                {'name': 'h', 'label': 'Height', 'symbol': 'h', 'units': ['m', 'cm', 'ft']}
            ]
        },
        {
            'id': 'potential_elastic',
            'title': "Elastic Potential Energy",
            'equation': "PE = ½ k x²",
            'desc': "Energy in springs.",
            'when_to_use': "Springs, bungee cords.",
            'example': "Compressed car suspension.",
            'vars': [
                {'name': 'PE', 'label': 'Potential Energy', 'symbol': 'PE', 'units': ['J', 'kJ']},
                {'name': 'k', 'label': 'Spring Constant', 'symbol': 'k', 'units': ['N/m', 'lb/ft']},
                {'name': 'x', 'label': 'Displacement', 'symbol': 'x', 'units': ['m', 'cm', 'ft']}
            ]
        },
        {
            'id': 'power_wt',
            'title': "Power (Work/Time)",
            'equation': "P = W / t",
            'desc': "Rate of doing work.",
            'when_to_use': "Engines, motors.",
            'example': "Lifting 100kg in 5 seconds.",
            'vars': [
                {'name': 'P', 'label': 'Power', 'symbol': 'P', 'units': ['W', 'kW', 'hp']},
                {'name': 'W', 'label': 'Work', 'symbol': 'W', 'units': ['J', 'kJ']},
                {'name': 't', 'label': 'Time', 'symbol': 't', 'units': ['s', 'min']}
            ]
        }
    ],
        'Circuits': [
        # === BASIC ELECTRICAL ===
        {
            'id': 'ohms_law',
            'title': "Ohm's Law",
            'equation': "V = I × R",
            'desc': "Voltage, current, resistance relationship.",
            'when_to_use': "Any resistor circuit.",
            'example': "12V battery, 4Ω resistor = 3A.",
            'vars': [
                {'name': 'V', 'label': 'Voltage', 'symbol': 'V', 'units': ['V', 'mV', 'kV']},
                {'name': 'I', 'label': 'Current', 'symbol': 'I', 'units': ['A', 'mA']},
                {'name': 'R', 'label': 'Resistance', 'symbol': 'R', 'units': ['Ω', 'kΩ', 'MΩ']}
            ]
        },
        {
            'id': 'power_vi',
            'title': "Power (V×I)",
            'equation': "P = V × I",
            'desc': "Electrical power consumption.",
            'when_to_use': "Device power ratings.",
            'example': "120V × 5A = 600W.",
            'vars': [
                {'name': 'P', 'label': 'Power', 'symbol': 'P', 'units': ['W', 'kW']},
                {'name': 'V', 'label': 'Voltage', 'symbol': 'V', 'units': ['V', 'mV', 'kV']},
                {'name': 'I', 'label': 'Current', 'symbol': 'I', 'units': ['A', 'mA']}
            ]
        },
        {
            'id': 'energy_pt',
            'title': "Electrical Energy",
            'equation': "E = P × t",
            'desc': "Total energy over time.",
            'when_to_use': "Electricity bills, battery life.",
            'example': "100W × 5h = 0.5kWh.",
            'vars': [
                {'name': 'E', 'label': 'Energy', 'symbol': 'E', 'units': ['J', 'kWh']},
                {'name': 'P', 'label': 'Power', 'symbol': 'P', 'units': ['W', 'kW']},
                {'name': 't', 'label': 'Time', 'symbol': 't', 'units': ['s', 'h']}
            ]
        },

        # === RESISTANCE ===
        {
            'id': 'resistivity',
            'title': "Resistivity",
            'equation': "R = ρ × L / A",
            'desc': "Wire/conductor resistance.",
            'when_to_use': "Cable sizing.",
            'example': "Copper wire: ρ=1.68×10⁻⁸Ω·m.",
            'vars': [
                {'name': 'R', 'label': 'Resistance', 'symbol': 'R', 'units': ['Ω', 'kΩ']},
                {'name': 'rho', 'label': 'Resistivity', 'symbol': 'ρ', 'units': ['Ω·m', 'μΩ·m']},
                {'name': 'L', 'label': 'Length', 'symbol': 'L', 'units': ['m', 'cm']},
                {'name': 'A', 'label': 'Area', 'symbol': 'A', 'units': ['m²', 'mm²']}
            ]
        },
        {
            'id': 'series_resistors',
            'title': "Series Resistors",
            'equation': "R_total = R₁ + R₂ + R₃",
            'desc': "Resistors in series.",
            'when_to_use': "End-to-end connection.",
            'example': "100Ω + 200Ω + 300Ω = 600Ω.",
            'vars': [
                {'name': 'R_total', 'label': 'Total R', 'symbol': 'R_total', 'units': ['Ω', 'kΩ']},
                {'name': 'R1', 'label': 'R₁', 'symbol': 'R₁', 'units': ['Ω', 'kΩ']},
                {'name': 'R2', 'label': 'R₂', 'symbol': 'R₂', 'units': ['Ω', 'kΩ']},
                {'name': 'R3', 'label': 'R₃', 'symbol': 'R₃', 'units': ['Ω', 'kΩ']}
            ]
        },
        {
            'id': 'parallel_resistors',
            'title': "Parallel Resistors",
            'equation': "1/R_total = 1/R₁ + 1/R₂ + 1/R₃",
            'desc': "Resistors in parallel.",
            'when_to_use': "Same voltage across all.",
            'example': "3×100Ω = 33.3Ω total.",
            'vars': [
                {'name': 'R_total', 'label': 'Total R', 'symbol': 'R_total', 'units': ['Ω', 'kΩ']},
                {'name': 'R1', 'label': 'R₁', 'symbol': 'R₁', 'units': ['Ω', 'kΩ']},
                {'name': 'R2', 'label': 'R₂', 'symbol': 'R₂', 'units': ['Ω', 'kΩ']},
                {'name': 'R3', 'label': 'R₃', 'symbol': 'R₃', 'units': ['Ω', 'kΩ']}
            ]
        },

        # === CAPACITORS ===
        {
            'id': 'capacitance',
            'title': "Capacitance",
            'equation': "C = Q / V",
            'desc': "Charge storage capacity.",
            'when_to_use': "Capacitor selection.",
            'example': "100μC at 10V = 10μF.",
            'vars': [
                {'name': 'C', 'label': 'Capacitance', 'symbol': 'C', 'units': ['F', 'μF', 'nF']},
                {'name': 'Q', 'label': 'Charge', 'symbol': 'Q', 'units': ['C', 'μC']},
                {'name': 'V', 'label': 'Voltage', 'symbol': 'V', 'units': ['V']}
            ]
        },
        {
            'id': 'series_caps',
            'title': "Series Capacitors",
            'equation': "1/C_total = 1/C₁ + 1/C₂ + 1/C₃",
            'desc': "Capacitors in series.",
            'when_to_use': "Voltage division.",
            'example': "3×100μF = 33.3μF.",
            'vars': [
                {'name': 'C_total', 'label': 'Total C', 'symbol': 'C_total', 'units': ['F', 'μF']},
                {'name': 'C1', 'label': 'C₁', 'symbol': 'C₁', 'units': ['F', 'μF']},
                {'name': 'C2', 'label': 'C₂', 'symbol': 'C₂', 'units': ['F', 'μF']},
                {'name': 'C3', 'label': 'C₃', 'symbol': 'C₃', 'units': ['F', 'μF']}
            ]
        },
        {
            'id': 'parallel_caps',
            'title': "Parallel Capacitors",
            'equation': "C_total = C₁ + C₂ + C₃",
            'desc': "Capacitors in parallel.",
            'when_to_use': "Charge addition.",
            'example': "3×100μF = 300μF.",
            'vars': [
                {'name': 'C_total', 'label': 'Total C', 'symbol': 'C_total', 'units': ['F', 'μF']},
                {'name': 'C1', 'label': 'C₁', 'symbol': 'C₁', 'units': ['F', 'μF']},
                {'name': 'C2', 'label': 'C₂', 'symbol': 'C₂', 'units': ['F', 'μF']},
                {'name': 'C3', 'label': 'C₃', 'symbol': 'C₃', 'units': ['F', 'μF']}
            ]
        },
        {
            'id': 'cap_reactance',
            'title': "Capacitive Reactance",
            'equation': "X_C = 1/(2πfC)",
            'desc': "AC impedance of capacitor.",
            'when_to_use': "AC filter design.",
            'example': "1μF @ 60Hz = 2.65kΩ.",
            'vars': [
                {'name': 'Xc', 'label': 'Reactance', 'symbol': 'X_C', 'units': ['Ω', 'kΩ']},
                {'name': 'f', 'label': 'Frequency', 'symbol': 'f', 'units': ['Hz', 'kHz']},
                {'name': 'C', 'label': 'Capacitance', 'symbol': 'C', 'units': ['F', 'μF']}
            ]
        },
        {
            'id': 'rc_time_constant',
            'title': "RC Time Constant",
            'equation': "τ = R × C",
            'desc': "RC circuit response time.",
            'when_to_use': "Timing circuits.",
            'example': "10kΩ × 1μF = 10ms.",
            'vars': [
                {'name': 'tau', 'label': 'Time Constant', 'symbol': 'τ', 'units': ['s', 'ms']},
                {'name': 'R', 'label': 'Resistance', 'symbol': 'R', 'units': ['Ω', 'kΩ']},
                {'name': 'C', 'label': 'Capacitance', 'symbol': 'C', 'units': ['F', 'μF']}
            ]
        },

        # === INDUCTORS ===
        {
            'id': 'ind_reactance',
            'title': "Inductive Reactance",
            'equation': "X_L = 2πfL",
            'desc': "AC impedance of inductor.",
            'when_to_use': "AC filter design.",
            'example': "10mH @ 60Hz = 3.77Ω.",
            'vars': [
                {'name': 'XL', 'label': 'Reactance', 'symbol': 'X_L', 'units': ['Ω', 'kΩ']},
                {'name': 'f', 'label': 'Frequency', 'symbol': 'f', 'units': ['Hz', 'kHz']},
                {'name': 'L', 'label': 'Inductance', 'symbol': 'L', 'units': ['H', 'mH']}
            ]
        },
        {
            'id': 'series_inductors',
            'title': "Series Inductors",
            'equation': "L_total = L₁ + L₂ + L₃",
            'desc': "Inductors in series.",
            'when_to_use': "Current same through all.",
            'example': "3×10mH = 30mH.",
            'vars': [
                {'name': 'L_total', 'label': 'Total L', 'symbol': 'L_total', 'units': ['H', 'mH']},
                {'name': 'L1', 'label': 'L₁', 'symbol': 'L₁', 'units': ['H', 'mH']},
                {'name': 'L2', 'label': 'L₂', 'symbol': 'L₂', 'units': ['H', 'mH']},
                {'name': 'L3', 'label': 'L₃', 'symbol': 'L₃', 'units': ['H', 'mH']}
            ]
        },
        {
            'id': 'parallel_inductors',
            'title': "Parallel Inductors",
            'equation': "1/L_total = 1/L₁ + 1/L₂ + 1/L₃",
            'desc': "Inductors in parallel.",
            'when_to_use': "Voltage same across all.",
            'example': "3×10mH = 3.33mH.",
            'vars': [
                {'name': 'L_total', 'label': 'Total L', 'symbol': 'L_total', 'units': ['H', 'mH']},
                {'name': 'L1', 'label': 'L₁', 'symbol': 'L₁', 'units': ['H', 'mH']},
                {'name': 'L2', 'label': 'L₂', 'symbol': 'L₂', 'units': ['H', 'mH']},
                {'name': 'L3', 'label': 'L₃', 'symbol': 'L₃', 'units': ['H', 'mH']}
            ]
        },
        {
            'id': 'rl_time_constant',
            'title': "RL Time Constant",
            'equation': "τ = L / R",
            'desc': "RL circuit response time.",
            'when_to_use': "Inductor timing circuits.",
            'example': "10mH / 100Ω = 0.1ms.",
            'vars': [
                {'name': 'tau', 'label': 'Time Constant', 'symbol': 'τ', 'units': ['s', 'ms']},
                {'name': 'L', 'label': 'Inductance', 'symbol': 'L', 'units': ['H', 'mH']},
                {'name': 'R', 'label': 'Resistance', 'symbol': 'R', 'units': ['Ω', 'kΩ']}
            ]
        },
{
            'id': 'impedance',
            'title': "Impedance Magnitude",
            'equation': "Z = √(R² + (X_L - X_C)²)",
            'desc': "Total AC opposition to current.",
            'when_to_use': "AC circuit analysis.",
            'example': "R=10Ω, X_L=15Ω, X_C=5Ω → Z=13Ω.",
            'vars': [
                {'name': 'Z', 'label': 'Impedance', 'symbol': 'Z', 'units': ['Ω', 'kΩ']},
                {'name': 'R', 'label': 'Resistance', 'symbol': 'R', 'units': ['Ω', 'kΩ']},
                {'name': 'XL', 'label': 'Inductive Reactance', 'symbol': 'X_L', 'units': ['Ω', 'kΩ']},
                {'name': 'Xc', 'label': 'Capacitive Reactance', 'symbol': 'X_C', 'units': ['Ω', 'kΩ']}
            ]
        },
        {
            'id': 'power_factor',
            'title': "Power Factor",
            'equation': "PF = cos(θ) = R / Z",
            'desc': "Real power fraction.",
            'when_to_use': "AC power calculations.",
            'example': "R=80Ω, Z=100Ω → PF=0.8.",
            'vars': [
                {'name': 'PF', 'label': 'Power Factor', 'symbol': 'PF', 'units': ['unitless']},
                {'name': 'R', 'label': 'Resistance', 'symbol': 'R', 'units': ['Ω']},
                {'name': 'Z', 'label': 'Impedance', 'symbol': 'Z', 'units': ['Ω']}
            ]
        },
        {
            'id': 'rms_voltage',
            'title': "RMS Voltage",
            'equation': "V_rms = V_peak / √2",
            'desc': "AC effective voltage.",
            'when_to_use': "AC-DC power equivalence.",
            'example': "170V peak = 120V RMS.",
            'vars': [
                {'name': 'Vrms', 'label': 'RMS Voltage', 'symbol': 'V_rms', 'units': ['V']},
                {'name': 'Vpeak', 'label': 'Peak Voltage', 'symbol': 'V_peak', 'units': ['V']}
            ]
        },
        {
            'id': 'rms_current',
            'title': "RMS Current",
            'equation': "I_rms = I_peak / √2",
            'desc': "AC effective current.",
            'when_to_use': "AC circuit power.",
            'example': "1.414A peak = 1A RMS.",
            'vars': [
                {'name': 'Irms', 'label': 'RMS Current', 'symbol': 'I_rms', 'units': ['A', 'mA']},
                {'name': 'Ipeak', 'label': 'Peak Current', 'symbol': 'I_peak', 'units': ['A', 'mA']}
            ]
        },
        {
            'id': 'resonant_freq',
            'title': "Resonant Frequency",
            'equation': "f_r = 1 / (2π√(LC))",
            'desc': "LC circuit resonance.",
            'when_to_use': "Tuning circuits, filters.",
            'example': "L=10mH, C=1μF → 1592Hz.",
            'vars': [
                {'name': 'fr', 'label': 'Resonant Freq', 'symbol': 'f_r', 'units': ['Hz', 'kHz']},
                {'name': 'L', 'label': 'Inductance', 'symbol': 'L', 'units': ['H', 'mH']},
                {'name': 'C', 'label': 'Capacitance', 'symbol': 'C', 'units': ['F', 'μF']}
            ]
        },

        # === AC POWER FORMULAS ===
        {
            'id': 'real_power',
            'title': "Real Power",
            'equation': "P = V_rms × I_rms × cos(θ)",
            'desc': "Actual power consumed.",
            'when_to_use': "AC power billing.",
            'example': "120V × 5A × 0.8 = 480W.",
            'vars': [
                {'name': 'P', 'label': 'Real Power', 'symbol': 'P', 'units': ['W', 'kW']},
                {'name': 'Vrms', 'label': 'RMS Voltage', 'symbol': 'V_rms', 'units': ['V']},
                {'name': 'Irms', 'label': 'RMS Current', 'symbol': 'I_rms', 'units': ['A']},
                {'name': 'PF', 'label': 'Power Factor', 'symbol': 'cos(θ)', 'units': ['unitless']}
            ]
        },
        {
            'id': 'reactive_power',
            'title': "Reactive Power",
            'equation': "Q = V_rms × I_rms × sin(θ)",
            'desc': "Reactive power (VARs).",
            'when_to_use': "Power factor correction.",
            'example': "120V × 5A × 0.6 = 360VAR.",
            'vars': [
                {'name': 'Q', 'label': 'Reactive Power', 'symbol': 'Q', 'units': ['VAR', 'kVAR']},
                {'name': 'Vrms', 'label': 'RMS Voltage', 'symbol': 'V_rms', 'units': ['V']},
                {'name': 'Irms', 'label': 'RMS Current', 'symbol': 'I_rms', 'units': ['A']},
                {'name': 'SF', 'label': 'Sin(θ)', 'symbol': 'sin(θ)', 'units': ['unitless']}
            ]
        },
        {
            'id': 'apparent_power',
            'title': "Apparent Power",
            'equation': "S = V_rms × I_rms",
            'desc': "Total AC power (VA).",
            'when_to_use': "Transformer sizing.",
            'example': "120V × 5A = 600VA.",
            'vars': [
                {'name': 'S', 'label': 'Apparent Power', 'symbol': 'S', 'units': ['VA', 'kVA']},
                {'name': 'Vrms', 'label': 'RMS Voltage', 'symbol': 'V_rms', 'units': ['V']},
                {'name': 'Irms', 'label': 'RMS Current', 'symbol': 'I_rms', 'units': ['A']}
            ]
        },
        {
            'id': 'three_phase_power',
            'title': "3-Phase Power",
            'equation': "P = √3 × V_line × I_line × PF",
            'desc': "Three-phase power.",
            'when_to_use': "Industrial motors.",
            'example': "√3×480V×50A×0.85=35kW.",
            'vars': [
                {'name': 'P', 'label': 'Total Power', 'symbol': 'P', 'units': ['W', 'kW']},
                {'name': 'Vline', 'label': 'Line Voltage', 'symbol': 'V_line', 'units': ['V', 'kV']},
                {'name': 'Iline', 'label': 'Line Current', 'symbol': 'I_line', 'units': ['A']},
                {'name': 'PF', 'label': 'Power Factor', 'symbol': 'PF', 'units': ['unitless']}
            ]
        },

        # === SEMICONDUCTORS ===
        {
            'id': 'diode_drop',
            'title': "Diode Voltage Drop",
            'equation': "V_d = I_d × R_d + V_f",
            'desc': "Diode forward voltage.",
            'when_to_use': "Power supply design.",
            'example': "20mA diode: 1.2V typical.",
            'vars': [
                {'name': 'Vd', 'label': 'Diode Voltage', 'symbol': 'V_d', 'units': ['V']},
                {'name': 'Id', 'label': 'Diode Current', 'symbol': 'I_d', 'units': ['A', 'mA']},
                {'name': 'Rd', 'label': 'Dynamic R', 'symbol': 'R_d', 'units': ['Ω']},
                {'name': 'Vf', 'label': 'Forward Voltage', 'symbol': 'V_f', 'units': ['V']}
            ]
        },
        {
            'id': 'transistor_gain',
            'title': "Current Gain (β)",
            'equation': "β = I_c / I_b",
            'desc': "Transistor amplification.",
            'when_to_use': "BJT amplifier design.",
            'example': "I_c=10mA, I_b=50μA → β=200.",
            'vars': [
                {'name': 'beta', 'label': 'Current Gain', 'symbol': 'β', 'units': ['unitless']},
                {'name': 'Ic', 'label': 'Collector Current', 'symbol': 'I_c', 'units': ['A', 'mA']},
                {'name': 'Ib', 'label': 'Base Current', 'symbol': 'I_b', 'units': ['A', 'μA']}
            ]
        },
        {
            'id': 'opamp_gain',
            'title': "Op-Amp Gain",
            'equation': "A_v = -R_f / R_in",
            'desc': "Inverting amplifier gain.",
            'when_to_use': "Op-amp circuits.",
            'example': "R_f=10kΩ, R_in=1kΩ → Gain=-10.",
            'vars': [
                {'name': 'Av', 'label': 'Voltage Gain', 'symbol': 'A_v', 'units': ['unitless']},
                {'name': 'Rf', 'label': 'Feedback R', 'symbol': 'R_f', 'units': ['Ω', 'kΩ']},
                {'name': 'Rin', 'label': 'Input R', 'symbol': 'R_in', 'units': ['Ω', 'kΩ']}
            ]
        }
    ],

    'Waves & Oscillations': [
        {
            'id': 'wave_v',
            'title': "Wave Velocity",
            'equation': "v = f × λ",
            'desc': "Wave speed from frequency and wavelength.",
            'when_to_use': "Sound, light, water waves.",
            'example': "Speed of sound = 343 m/s.",
            'vars': [
                {'name': 'v', 'label': 'Wave Velocity', 'symbol': 'v', 'units': ['m/s', 'km/h']},
                {'name': 'f', 'label': 'Frequency', 'symbol': 'f', 'units': ['Hz', 'kHz']},
                {'name': 'lam', 'label': 'Wavelength', 'symbol': 'λ', 'units': ['m', 'nm', 'mm']}
            ]
        },
        {
            'id': 'frequency',
            'title': "Frequency from Period",
            'equation': "f = 1 / T",
            'desc': "Oscillations per second.",
            'when_to_use': "Pendulums, springs.",
            'example': "2s period = 0.5 Hz.",
            'vars': [
                {'name': 'f', 'label': 'Frequency', 'symbol': 'f', 'units': ['Hz', 'kHz']},
                {'name': 'T', 'label': 'Period', 'symbol': 'T', 'units': ['s', 'ms']}
            ]
        },
        {
            'id': 'angular_frequency',
            'title': "Angular Frequency",
            'equation': "ω = 2πf",
            'desc': "Rotational frequency.",
            'when_to_use': "Simple harmonic motion.",
            'example': "Convert Hz to rad/s.",
            'vars': [
                {'name': 'omega', 'label': 'Angular Frequency', 'symbol': 'ω', 'units': ['rad/s']},
                {'name': 'f', 'label': 'Frequency', 'symbol': 'f', 'units': ['Hz', 'kHz']}
            ]
        },
        {
            'id': 'period',
            'title': "Period from Frequency",
            'equation': "T = 1 / f",
            'desc': "Time per oscillation.",
            'when_to_use': "Timing circuits, pendulums.",
            'example': "100 Hz = 0.01s period.",
            'vars': [
                {'name': 'T', 'label': 'Period', 'symbol': 'T', 'units': ['s', 'ms']},
                {'name': 'f', 'label': 'Frequency', 'symbol': 'f', 'units': ['Hz', 'kHz']}
            ]
        }
    ]
}

def get_formula_by_id(fid):
    """Helper to find formula by ID across all categories."""
    for category, formulas in physics_library.items():
        for formula in formulas:
            if formula['id'] == fid:
                return formula
    return None