import numpy as np
import matplotlib.pyplot as plt

class Projectile:
    def __init__(self, v0, angle_deg, mass=1.0, drag_coef=0.1):
        self.v0 = v0
        self.angle = np.radians(angle_deg)
        self.mass = mass
        self.drag = drag_coef
        self.g = 9.81

    def simulate(self, dt=0.01):
        x, y = 0, 0
        vx = self.v0 * np.cos(self.angle)
        vy = self.v0 * np.sin(self.angle)
        xs, ys = [x], [y]

        while y >= 0:
            v = np.sqrt(vx**2 + vy**2)
            ax = -self.drag * v * vx / self.mass
            ay = -self.g - self.drag * v * vy / self.mass
            vx += ax * dt
            vy += ay * dt
            x += vx * dt
            y += vy * dt
            xs.append(x)
            ys.append(y)
        return xs, ys

# Example usage
proj = Projectile(v0=50, angle_deg=45, drag_coef=0.05)
x_vals, y_vals = proj.simulate()

plt.plot(x_vals, y_vals)
plt.title("Projectile Motion with Air Resistance")
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.show()
