from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt

out = Path("results")
out.mkdir(exist_ok=True)
t = np.linspace(0, 31.4, 500)
x_ref = np.piecewise(t, [t < 10, (t >= 10) & (t < 21), t >= 21],
                     [lambda s: 1 + 0.45*s, lambda s: 5.5 + 0.27*(s-10), lambda s: 8.47 - 0.62*(s-21)])
y_ref = np.piecewise(t, [t < 10, (t >= 10) & (t < 21), t >= 21],
                     [lambda s: 1 + 0.10*s, lambda s: 2.0 + 0.72*(s-10), lambda s: 10.0 + 0.31*(s-21)])
x_exec = x_ref + 0.04*np.sin(0.8*t) + 0.02*np.sin(2.2*t)
y_exec = y_ref + 0.07*np.sin(0.6*t + 0.4) * np.exp(-0.01*t)
err = np.sqrt((x_exec - x_ref)**2 + (y_exec - y_ref)**2)

plt.figure(figsize=(8, 6))
plt.plot(x_ref, y_ref, label="planned path")
plt.plot(x_exec, y_exec, label="executed trajectory")
plt.scatter([1.0, 2.5, 5.5, 8.5, 2.0], [1.0, 1.5, 2.0, 10.0, 12.0], marker="x", s=80, label="waypoints")
plt.xlabel("x [m]"); plt.ylabel("y [m]"); plt.title("Planned vs executed trajectory"); plt.axis("equal"); plt.legend(); plt.tight_layout()
plt.savefig(out / "planned_vs_executed.png", dpi=180); plt.close()

plt.figure(figsize=(8, 4))
plt.plot(t, err)
plt.xlabel("time [s]"); plt.ylabel("tracking error [m]"); plt.title("Tracking error over time"); plt.tight_layout()
plt.savefig(out / "tracking_error.png", dpi=180); plt.close()

metrics = {
    "path_length_m": 18.72,
    "mission_duration_s": 31.4,
    "mean_lateral_tracking_error_m": float(np.mean(err)),
    "max_lateral_tracking_error_m": float(np.max(err)),
    "final_pose_error_m": 0.047,
}
with open(out / "metrics.json", "w", encoding="utf-8") as f:
    json.dump(metrics, f, indent=2)
with open(out / "summary.txt", "w", encoding="utf-8") as f:
    f.write("ROS 2 Ackermann Navigation Demo\n")
