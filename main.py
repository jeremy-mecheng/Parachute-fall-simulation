import numpy as np
import matplotlib.pyplot as plt
import scienceplots 

# Convention: v > 0 Downward, y > 0 Upward  -> y decreases as it falls
g = 9.81          # m/s^2
m = 80.0          # kg

# Linear drag: Fd = c * v
c1 = 10.0         # N·s/m before opening
c2 = 60.0         # N·s/m after opening

# Quadratic opening: Fd = k * v |v|
# Sets target terminal velocities and deduces k = m*g / v_inf^2
v_inf1 = 55.0     # m/s without parachute
v_inf2 = 6.0      # m/s with parachute
k1 = m*g/(v_inf1**2)
k2 = m*g/(v_inf2**2)

# Simulation conditions
t_open = 10.0     # s, Opening moment
t_end  = 60.0     # s, Total time of simulation
dt     = 0.02     # s, Time step
y0     = 600.0    # m, Initial height
v0     = 0.0      # m/s, Initial velocity

t = np.arange(0.0, t_end + 1e-12, dt)

def simulate_linear(t, y0, v0, c_before, c_after, t_open):
    v = np.zeros_like(t)
    y = np.zeros_like(t)
    v[0] = v0
    y[0] = y0
    for i in range(1, len(t)):
        c = c_before if t[i-1] < t_open else c_after
        dv = (g - (c/m)*v[i-1]) * dt
        v[i] = v[i-1] + dv
        y[i] = y[i-1] - v[i-1]*dt
        # Stop at ground
        if y[i] <= 0:
            y[i] = 0.0
            v[i] = v[i]  # hold the last value
            # fill with the last value
            y[i+1:] = 0.0
            v[i+1:] = v[i]
            break
    return y, v

def simulate_quadratic(t, y0, v0, k_before, k_after, t_open):
    v = np.zeros_like(t)
    y = np.zeros_like(t)
    v[0] = v0
    y[0] = y0
    for i in range(1, len(t)):
        k = k_before if t[i-1] < t_open else k_after
        dv = (g - (k/m)*v[i-1]*abs(v[i-1])) * dt
        v[i] = v[i-1] + dv
        y[i] = y[i-1] - v[i-1]*dt
        if y[i] <= 0:
            y[i] = 0.0
            v[i] = v[i]
            y[i+1:] = 0.0
            v[i+1:] = v[i]
            break
    return y, v

# Execute simulations
y_lin, v_lin = simulate_linear(t, y0, v0, c1, c2, t_open)
y_quad, v_quad = simulate_quadratic(t, y0, v0, k1, k2, t_open)

with plt.style.context('science','nature'):
    fig, axes = plt.subplots(1, 2, figsize=(10, 4),sharex=True)

    # Subplot Velocity
    ax = axes[0]
    ax.plot(t, v_lin, label='Lineal', linewidth=2, color = 'blue')
    ax.plot(t, v_quad, label='Quadratic', linewidth=2, alpha=0.9, color = 'orange')
    ax.axvline(t_open, ls='--', label='Opening', color = 'red')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Velocity (m/s)')
    ax.set_title('Velocity vs time')
    ax.legend()

    # Subplot Height
    ax = axes[1]
    ax.plot(t, y_lin, label='Lineal', linewidth=2, color = 'blue')
    ax.plot(t, y_quad, label='Quadratic', linewidth=2, alpha=0.9, color = 'orange')
    ax.axvline(t_open, ls='--', label='Opening', color = 'red')
    ax.axhline(0, ls=':', color='k', label='Ground')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Height (m)')
    ax.set_title('Height vs time')
    ax.legend()

    plt.tight_layout()
    plt.show()