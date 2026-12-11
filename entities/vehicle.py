from ursina import *


class Vehicle(Entity):
    """Coche Low Poly con movimiento arcade (W/S acelerar-frenar, A/D girar)."""

    def __init__(self, position=(0, 1, 0), body_color=color.red, **kwargs):
        super().__init__(
            model='cube',
            color=body_color,
            scale=(1.6, 0.6, 3),
            position=position,
            collider='box',
            **kwargs
        )
        # Cabina (la escala del hijo se multiplica por la del padre)
        Entity(parent=self, model='cube', color=color.dark_gray,
            scale=(0.75, 0.8, 0.45), position=(0, 0.8, -0.1))

        self.speed = 0
        self.can_move = True
        self.max_speed = 30
        self.max_reverse = -10
        self.acceleration = 15
        self.brake_force = 25
        self.friction = 8
        self.turn_speed = 90

    def update(self):
        if not self.can_move:
            return
        dt = time.dt

        # Acelerar, frenar o marcha atrás
        if held_keys['w']:
            self.speed += self.acceleration * dt
        elif held_keys['s']:
            self.speed -= self.brake_force * dt
        else:
            # Fricción: tiende a cero sin pasarse
            if self.speed > 0:
                self.speed = max(0, self.speed - self.friction * dt)
            elif self.speed < 0:
                self.speed = min(0, self.speed + self.friction * dt)

        self.speed = clamp(self.speed, self.max_reverse, self.max_speed)

        # Giro proporcional a la velocidad (no gira parado)
        turn = (held_keys['d'] - held_keys['a']) * self.turn_speed
        self.rotation_y += turn * (self.speed / self.max_speed) * dt

        # Avance y altura fija sobre el suelo
        self.position += self.forward * self.speed * dt
        self.y = 0.3