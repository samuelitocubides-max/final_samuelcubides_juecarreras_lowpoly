from ursina import *
import math

class BaseMap(Entity):
    HALF_X = 80
    HALF_Z = 60
    ROAD_W = 16


    map_name = "Base"
    ground_color = color.rgb(120, 170, 90)
    road_color = color.rgb(60, 60, 65)
    sky_color = color.rgb(150, 200, 255)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Sky(parent=self, color=self.sky_color)
        Entity(parent=self, model="plane", scale=500, color=self.ground_color)
        self.build_road()
        self.decorate()
    def _build_road(self):
        hx, hz, w = self.HALF_X, self.HALF_Z, self.ROAD_W
        h = 0.05
        segments = [
            ((0, 0.03, -hz), (2 * hx + w, h, w)),   # recta inferior (salida)
            ((0, 0.03, hz), (2 * hx + w, h, w)),    # recta superior
            ((-hx, 0.03, 0), (w, h, 2 * hz + w)),   # lateral izquierdo
            ((hx, 0.03, 0), (w, h, 2 * hz + w)),    # lateral derecho
        ]

        for pos, scl in segments:
            Entity(parent=self, model="cube", color=self.road_color,
                position=pos, scale=scl)

        Entity(parent=self, model="cube", color=color.white,
            position=(-10, 0.06, -hz), scale=(1, h, w))

    def distance_to_track(self, x, z):

        ax, az = abs(x), abs(z)

        if ax <= self.HALF_X and az <= self.HALF_Z:
            return min(self.HALF_X - ax, self.HALF_Z - az)
        return math.hypost(max(ax - self.HALF_X, 0), max(az - self.HALF_Z, 0))





