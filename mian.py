import re

a = 'Aa'
print(re.match('a', a))


# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.animation import FuncAnimation

# u = np.linspace(0, 2 * np.pi, 160)
# v = np.linspace(0, np.pi, 90)
# u, v = np.meshgrid(u, v)

# fig = plt.figure(figsize=(10, 8))
# ax = fig.add_subplot(111, projection="3d")

# fig.patch.set_facecolor("black")
# ax.set_facecolor("black")

# def update(frame):
#     ax.clear()

#     t = frame * 0.035

#     r = (
#         1.7
#         + 0.35 * np.sin(3 * u + t)
#         + 0.25 * np.sin(4 * v - t)
#         + 0.18 * np.sin(2 * u + 3 * v + t)
#     )

#     x = r * np.sin(v) * np.cos(u)
#     y = r * np.sin(v) * np.sin(u)
#     z = r * np.cos(v)

#     ax.plot_wireframe(
#         x, y, z,
#         rstride=2,
#         cstride=2,
#         linewidth=0.45,
#         color="cyan"
#     )

#     ax.set_xlim(-3, 3)
#     ax.set_ylim(-3, 3)
#     ax.set_zlim(-3, 3)

#     ax.set_axis_off()

#     # Fixed camera. No rotation.
#     ax.view_init(elev=25, azim=45)

# ani = FuncAnimation(fig, update, frames=2000, interval=30, repeat=True)

# plt.show()