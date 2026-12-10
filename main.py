from ursina import *
import config

def main():
    app = Ursina(
        title=config.WINDOW_TITLE,
        size=config.WINDOW_SIZE,
        fullscreen=config.FULLSCREEN,
        borderles=False,
    )

    cubo = Entity(model="cube", color=color.orange, scale=2)
    cubo.update = lambda: setattr(cubo, "rotation_y", cubo.rotation_y + 1)

    app.run

if __name__ == "__main__":
    main()  