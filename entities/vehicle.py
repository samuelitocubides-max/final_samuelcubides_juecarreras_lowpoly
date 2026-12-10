from ursina import *

class Vehicle(Entity):
    def __init__ (self, car_color=color.red, controls=None, **kwargs):
        super().__init__(**kwargs)
        self.controls = controls
        self.speed = 0
        self.max_speed = 25
        self.acceleration = 12
        self.brake_force = 20
        self.friction = 6
        self.turn_speed = 90

        self.build_model(car_color)

    def build_model(self, car_color):
        Entity(parent=self ,model="cube", color=car_color, scale=(1.8, 0.6, 3.6), y=0.5)

        Entity(parent=self ,model="cube", color=color.dark_gray, scale=(1.4, 0.5, 1.6), y=1.0, z=0.2)


        for x in (-1, 1):
            for z in (-1.2, 1.2):
                Entity(parent=self, model="cube", color=color.black,
                    scale=(0.3, 0.7, 0.7), position=(x, 0.35, z))

    def update(self):
        if not self.controls:
            return

        up = held_keys = held_keys[self.controls["up"]]
        down = held_keys = held_keys[self.controls["down"]]
        left = held_keys = held_keys[self.controls["left"]]
        right = held_keys = held_keys[self.controls["right"]]

        if up:
            self.speed += self.acceleration * time.dt
        elif down:
            self.speed -= self.brake_force * time.dt
        else:
            if self.speed > 0:
                self.speed = max(0, self.speed - self.friction * time.dt)
            else:
                self.speed = min(0, self.speed + self.friction * time.dt)

        self.speed = clamp(self.speed, -self.max_speed /3, self.max_speed)

        if abs(self.speed) > 0.5:
            direction = 1 if self.speed > 0 else -1
            self.rotation_y += (right - left) * self.turn_speed * time.dt * direction

        self.position += self.forward * self.speed * time.dt

        
        

