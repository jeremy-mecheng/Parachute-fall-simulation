import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

# ---------------- Physical and numerical parameters ----------------
g = 9.81      # m/s^2
m = 80.0      # kg
c1 = 10.0     # N*s/m   (Drag coeff. before opening)
c2 = 60.0     # N*s/m   (Drag coeff. after opening)
t_open = 10.0 # s       (Opening time)
dt = 0.02     # s       (Time step)
y0 = 700.0    # m       (Initial height)
v0 = 0.0      # m/s     (Initial velocity)

# ---------------- Integration to impact ----------------
t = [0.0]
v = [v0]
y = [y0]

while y[-1] > 0.0:
    c = c1 if t[-1] < t_open else c2
    # dv/dt = g - (c/m) v   
    dv = (g - (c/m)*v[-1]) * dt
    v_next = v[-1] + dv
    y_next = y[-1] - v[-1]*dt  

    v.append(v_next)
    y.append(y_next)
    t.append(t[-1] + dt)

# Final adjust, y=0 (lineal interpolation)
if y[-1] < 0 and len(y) >= 2:
    y1, y2 = y[-2], y[-1]
    t1, t2 = t[-2], t[-1]
    v1, v2 = v[-2], v[-1]
    if y2 != y1:
        alpha = y1 / (y1 - y2)   
        t[-1] = t1 + alpha*(t2 - t1)
        y[-1] = 0.0
        v[-1] = v1 + alpha*(v2 - v1)

t = np.array(t); y = np.array(y); v = np.array(v)

# ---------------- Animation ----------------
fig, ax = plt.subplots(figsize=(4, 6))

# Axis: horizontal "false", vertical = height
ax.set_xlim(-1, 1)
ax.set_ylim(-0.05*y0, y0*1.05)
ax.set_xlabel("x")
ax.set_ylabel("Height (m)")
ax.set_title("Parachute falling (Linear drag)")
ax.grid(True)

# Ground line
ax.axhline(0, ls="--", lw=1)

# Point in x=0
point, = ax.plot([0], [y[0]], "o", ms=8)

# Informative text
txt = ax.text(0.02, 0.95, "", transform=ax.transAxes, ha="left", va="top")

# Configuración de frames para ~30 fps
fps = 30
interval_ms = 1000 / fps
k = max(1, int(round((1.0/fps)/dt)))  # saltar k pasos para aproximar 30 fps
frames = np.arange(0, len(t), k)

def init():
    point.set_data([0], [y[0]])
    txt.set_text(f"t_open = {t_open:.1f} s")
    return point, txt

def update(i):
    idx = frames[i] if isinstance(i, (int, np.integer)) else i
    point.set_data([0], [y[idx]])
    txt.set_text(f"t = {t[idx]:.2f} s\nv = {v[idx]:.2f} m/s\ny = {y[idx]:.2f} m")
    return point, txt

ani = FuncAnimation(fig, update, frames=len(frames), init_func=init,
                    interval=interval_ms, blit=True, repeat=False)

# Save as GIF
output = "parachute_fall.gif"
ani.save(output, writer=PillowWriter(fps=fps))
print(f"GIF guardado: {output}")

# Show in the notebook
from IPython.display import Image
Image(filename="parachute_fall.gif")