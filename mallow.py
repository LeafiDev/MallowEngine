
import time as _time
import sdl3


_window = None
_renderer = None


def clear(color="#1E1E1E"):
    color = color.lstrip("#")

    sdl3.SDL_SetRenderDrawColor(
        _renderer,
        int(color[0:2], 16),
        int(color[2:4], 16),
        int(color[4:6], 16),
        255
    )

    sdl3.SDL_RenderClear(_renderer)


def line(x1, y1, x2, y2, color="#FFFFFF"):
    color = color.lstrip("#")

    sdl3.SDL_SetRenderDrawColor(
        _renderer,
        int(color[0:2], 16),
        int(color[2:4], 16),
        int(color[4:6], 16),
        255
    )

    sdl3.SDL_RenderLine(
        _renderer,
        float(x1), float(y1),
        float(x2), float(y2)
    )


font = None
font_size = 32
_font = None


def text(value, x, y, color="#FFFFFF"):
    if not _font:
        return

    color = color.lstrip("#")
    value = str(value).encode()

    surface = sdl3.TTF_RenderText_Blended(
        _font,
        value,
        len(value),
        sdl3.SDL_Color(
            int(color[0:2], 16),
            int(color[2:4], 16),
            int(color[4:6], 16),
            255
        )
    )

    if not surface:
        return

    texture = sdl3.SDL_CreateTextureFromSurface(
        _renderer,
        surface
    )

    if texture:
        rect = sdl3.SDL_FRect(
            float(x),
            float(y),
            float(surface.contents.w),
            float(surface.contents.h)
        )

        sdl3.SDL_RenderTexture(
            _renderer,
            texture,
            None,
            rect
        )

        sdl3.SDL_DestroyTexture(texture)

    sdl3.SDL_DestroySurface(surface)


delta = 0.0
time = 0.0

_last_time = 0.0
_start_time = 0.0


def _update_time():
    global delta, time, _last_time, _start_time

    now = _time.perf_counter()

    if not _last_time:
        _last_time = now
        _start_time = now

    delta = now - _last_time
    time = now - _start_time

    _last_time = now


_running = False

mouse_x = 0.0
mouse_y = 0.0

mouse_left = False
mouse_middle = False
mouse_right = False


def close():
    global _running
    _running = False


def is_open():
    return _running


def _events():
    global _running
    global mouse_x, mouse_y
    global mouse_left, mouse_middle, mouse_right

    event = sdl3.SDL_Event()

    while sdl3.SDL_PollEvent(event):
        if event.type == sdl3.SDL_EVENT_QUIT:
            _running = False

        elif event.type == sdl3.SDL_EVENT_MOUSE_MOTION:
            mouse_x = event.motion.x
            mouse_y = event.motion.y

        elif event.type == sdl3.SDL_EVENT_MOUSE_BUTTON_DOWN:
            if event.button.button == sdl3.SDL_BUTTON_LEFT:
                mouse_left = True
            elif event.button.button == sdl3.SDL_BUTTON_MIDDLE:
                mouse_middle = True
            elif event.button.button == sdl3.SDL_BUTTON_RIGHT:
                mouse_right = True

        elif event.type == sdl3.SDL_EVENT_MOUSE_BUTTON_UP:
            if event.button.button == sdl3.SDL_BUTTON_LEFT:
                mouse_left = False
            elif event.button.button == sdl3.SDL_BUTTON_MIDDLE:
                mouse_middle = False
            elif event.button.button == sdl3.SDL_BUTTON_RIGHT:
                mouse_right = False


def _start(settings):
    global _window, _renderer, _font

    if not sdl3.SDL_Init(sdl3.SDL_INIT_VIDEO):
        raise RuntimeError("Failed to initialize SDL3.")

    if not sdl3.TTF_Init():
        sdl3.SDL_Quit()
        raise RuntimeError("Failed to initialize SDL_ttf.")

    title = settings.get("title", "Mallow")
    width, height = settings.get("size", (1280, 720))

    flags = 0

    if settings.get("fullscreen", False):
        flags |= sdl3.SDL_WINDOW_FULLSCREEN

    if settings.get("borderless", False):
        flags |= sdl3.SDL_WINDOW_BORDERLESS

    if settings.get("resizable", True):
        flags |= sdl3.SDL_WINDOW_RESIZABLE

    _window = sdl3.SDL_CreateWindow(
        title.encode(),
        width,
        height,
        flags
    )

    if not _window:
        sdl3.TTF_Quit()
        sdl3.SDL_Quit()
        raise RuntimeError("Failed to create window.")

    _renderer = sdl3.SDL_CreateRenderer(
        _window,
        None
    )

    if not _renderer:
        sdl3.SDL_DestroyWindow(_window)
        sdl3.TTF_Quit()
        sdl3.SDL_Quit()
        raise RuntimeError("Failed to create renderer.")

    font_path = settings.get("font")

    if font_path:
        _font = sdl3.TTF_OpenFont(
            font_path.encode(),
            settings.get("font_size", 32)
        )


def _stop():
    global _window, _renderer, _font

    if _font:
        sdl3.TTF_CloseFont(_font)

    if _renderer:
        sdl3.SDL_DestroyRenderer(_renderer)

    if _window:
        sdl3.SDL_DestroyWindow(_window)

    sdl3.TTF_Quit()
    sdl3.SDL_Quit()

    _font = None
    _renderer = None
    _window = None


def run(project):
    global _running, time, delta, _last_time, _start_time

    _running = True
    time = 0.0
    delta = 0.0
    _last_time = 0.0
    _start_time = 0.0

    _start(project.get("window", {}))

    try:
        if init := project.get("init"):
            init()

        steps = project.get("draw", [])

        while _running:
            _update_time()
            _events()

            for step in steps:
                step()

            sdl3.SDL_RenderPresent(_renderer)

    finally:
        _running = False
        _stop()
