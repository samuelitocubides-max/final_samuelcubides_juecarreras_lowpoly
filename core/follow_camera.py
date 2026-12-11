from ursina import *


class FollowCamera(Entity):
    """Cámara en tercera persona que sigue a un objetivo con suavizado."""

    def __init__(self, target, distance=14, height=6, smooth=6):
        super().__init__()
        self.target = target
        self.distance = distance
        self.height = height
        self.smooth = smooth
        camera.position = self._desired_position()

    def _desired_position(self):
        return (self.target.world_position
                + self.target.back * self.distance
                + Vec3(0, self.height, 0))

    def update(self):
        camera.position = lerp(camera.position, self._desired_position(),
                               time.dt * self.smooth)
        camera.look_at(self.target.world_position + Vec3(0, 1.5, 0))