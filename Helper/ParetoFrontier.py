import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

s = [i for i in range(21)]
d_en = [0, 0, 538, 856, 1308, 1672, 2420, 2784, 3162, 3606, 4300, 4744, 6086, 6974, 8316, 9824, 11224, 12722, 14214, 15732, 17258]
d_pt = [0, 0, 330, 654, 1098, 1792, 2236, 2660, 3026, 3470, 4164, 4608, 5950, 6838, 8180, 9688, 11088, 12586, 14078, 15596, 17122]
d_cn = [0, 0, 1412, 1744, 2204, 2600, 3048, 3720, 4160, 4538, 4972, 5648, 6092, 7434, 8322, 9664, 11018, 12486, 13978, 15496, 17022]

plt.figure(figsize=(8, 5))

plt.plot(s, d_en, marker='o', label='Start: English')
plt.plot(s, d_pt, marker='o',  color='green', label='Start: Portuguese')
plt.plot(s, d_cn, marker='o',  color='red', label='Start: Chinese')

plt.xlabel('Number of languages learned (s)')
plt.ylabel('Total learning time (hours)')
plt.title('Pareto Frontiers')

plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))

plt.margins(x=0.1, y=0.1)
plt.gca().set_xlim(-2, 25)
plt.gca().set_ylim(-1000, max(d_en)+3000)
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

delta_en = np.diff(d_en)
delta_pt = np.diff(d_pt)
delta_cn = np.diff(d_cn)

s = np.arange(1, len(delta_en) + 1)

plt.figure(figsize=(8, 5))

plt.plot(s, delta_en, marker='o', label='Start: English')
plt.plot(s, delta_pt, marker='o', color='green', label='Start: Portuguese')
plt.plot(s, delta_cn, marker='o', color='red', label='Start: Chinese')

plt.xlabel('Number of languages learned (s)')
plt.ylabel('Marginal cost (hours)')
plt.title('Marginal Cost of Learning the Next Language')

plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()