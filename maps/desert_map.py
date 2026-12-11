import random
from ursina import *


class DesertMap(Entity):
    """Mapa del desierto: suelo, cielo, luz y decoración Low Poly."""

    def __init__(self, size=300, seed=1):
        super().__init__()
        random.seed(seed)
        self.size = size

        self.ground = Entity(parent=self, model='plane', scale=size,
                            color=color.rgb(230, 200, 140),
                            collider='box')
        Sky(color=color.rgb(150, 200, 235))
        DirectionalLight(parent=self, y=10, rotation=(45, -30, 0))
        AmbientLight(parent=self, color=color.rgba(120, 120, 120, 0.5))

        self._create_rocks(40)
        self._create_cacti(30)

    def _random_pos(self):
        half = self.size / 2 - 10
        while True:
            x, z = random.uniform(-half, half), random.uniform(-half, half)
            if abs(x) > 12 or abs(z) > 12:  # deja libre la zona de salida
                return x, z

    def _create_rocks(self, count):
        for _ in range(count):
            x, z = self._random_pos()
            s = random.uniform(1.5, 5)
            Entity(parent=self, model='icosphere', position=(x, s * 0.3, z),
                   scale=(s, s * 0.7, s),
                rotation=(0, random.uniform(0, 360), 0),
                color=color.rgb(150, 120, 90), collider='box')

    def _create_cacti(self, count):
        for _ in range(count):
            x, z = self._random_pos()
            h = random.uniform(3, 6)
            green = color.rgb(60, 140, 70)
            Entity(parent=self, model='cube', position=(x, h / 2, z),
                scale=(0.8, h, 0.8), color=green, collider='box')
            Entity(parent=self, model='cube',
                   position=(x + 0.9, h * 0.6, z), scale=(1.2, 0.6, 0.6),
                color=green)