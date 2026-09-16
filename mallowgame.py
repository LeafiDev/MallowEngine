import mallow


def game():
    mallow.clear("#000000")
    mallow.text(f"Time: {mallow.time:.2f}", mallow.mouse_x - 80, mallow.mouse_y + 55)


project = {
    "window": {
        "title": "My Cool Game",
        "size": (1280, 720),
        "font": "C:/Windows/Fonts/arial.ttf",
        "font_size": 32,
        "fullscreen": False,
        "borderless": False,
        "resizable": True,
        "closable": True,
    },

    "draw": [
        game,
    ],
}


mallow.run(project)