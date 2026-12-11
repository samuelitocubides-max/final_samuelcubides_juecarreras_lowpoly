from ursina import *
from modes.time_trial import TimeTrial
from maps.desert_map import DesertMap
from entities.vehicle import Vehicle
from core.follow_camera import FollowCamera

app = Ursina()

window.title = 'Low Poly Racer'
window.color = color.rgb(150, 200, 235)

mapa = DesertMap()
jugador = Vehicle(position=(0, 1, 0))
FollowCamera(jugador)

TimeTrial(jugador, duration=120)
app.run()