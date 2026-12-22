import mallow as mlw

spots = []
last_x = 0
last_y = 0


def ui():
    pass


def map():
    global last_x, last_y

    mlw.clear("#000000")

    if mlw.mouse_left:
        spots.append([last_x, last_y, mlw.mouse_x, mlw.mouse_y])

    last_x = mlw.mouse_x
    last_y = mlw.mouse_y

    for line in spots:
        mlw.line(line[0], line[1], line[2], line[3], "#FF1613")


project = {
    "window": {
        "title": "My Cool Game",
        "size": (640, 480),
        "font": "C:/Windows/Fonts/arial.ttf",
        "font_size": 16,
        "fullscreen": False,
        "borderless": False,
        "resizable": False,
        "closable": True,
    },

    "draw": [
        ui,
        map
    ],
}


mlw.run(project)