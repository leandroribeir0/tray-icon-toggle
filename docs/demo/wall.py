"""Draws wall.jpg, the night sky behind the demo.

    python docs/demo/wall.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

N = 1600
rng = np.random.default_rng(7)
rng.normal(size=(2, N, N))  # keeps the stars where they are in the approved picture

y = ((np.arange(N) + .5) / N).astype("f4")
sky = [(0, "060b18"), (.45, "0d1a35"), (.75, "1d3358"), (.93, "3c5f86"), (1, "587b9c")]
stops = [s for s, _ in sky]
colors = np.array([[int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)] for _, c in sky], "f4")
column = np.stack([np.interp(y, stops, colors[:, i]) for i in range(3)], 1).astype("f4")
image = np.repeat(column[:, None], N, 1)

stars = np.zeros((N, N), "f4")
dy, dx = np.mgrid[-3:4, -3:4]
for _ in range(420):
    x, top = rng.integers(4, N - 4), int(rng.random() ** 1.4 * N * .72)
    light, size = rng.random() ** 3 * .8 + .12, rng.choice([1, 1, 1, 2])
    top = max(top - 3, 0)
    stars[top:top + 7, x - 3:x + 4] += light * np.exp(-(dx ** 2 + dy ** 2) / (size * .9))
image = image + stars[..., None] * np.array([.85, .92, 1], "f4") * (1 - y[:, None, None] * .9)

image += rng.normal(0, .0035, (N, N, 1)).astype("f4")  # hides banding
Image.fromarray((np.clip(image, 0, 1) * 255 + .5).astype("u1")).save(
    Path(__file__).with_name("wall.jpg"), quality=93, subsampling=0)
