from ursina import *


class TimeTrial(Entity):
    """Contrarreloj: cuenta atrás, velocímetro y reinicio con R."""

    def __init__(self, player, duration=180):
        super().__init__()
        self.player = player
        self.duration = duration          # segundos (120 a 240 = 2 a 4 min)
        self.time_left = duration
        self.finished = False
        self.start_pos = Vec3(*player.position)

        self.timer_text = Text(text='', position=(0, 0.45), origin=(0, 0),
                            scale=2)
        self.speed_text = Text(text='', position=(0.7, -0.45), origin=(0, 0),
                            scale=1.5)
        self.message = Text(text='', origin=(0, 0), scale=3, enabled=False)

    def update(self):
        self.speed_text.text = f'{abs(self.player.speed) * 3.6:.0f} km/h'

        if self.finished:
            return

        self.time_left -= time.dt
        if self.time_left <= 0:
            self.time_left = 0
            self._finish()

        minutes = int(self.time_left // 60)
        seconds = int(self.time_left % 60)
        self.timer_text.text = f'{minutes:02d}:{seconds:02d}'

    def _finish(self):
        self.finished = True
        self.player.speed = 0
        self.player.can_move = False
        self.message.text = '¡TIEMPO!\nPulsa R para reiniciar'
        self.message.enabled = True

    def input(self, key):
        if key == 'r':
            self.reset()

    def reset(self):
        self.time_left = self.duration
        self.finished = False
        self.player.position = self.start_pos
        self.player.rotation = (0, 0, 0)
        self.player.speed = 0
        self.player.can_move = True
        self.message.enabled = False