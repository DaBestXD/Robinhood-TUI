import curses
import time
from .constants import INTRO_TEXT


def startup(window: curses.window) -> None:
    curses.curs_set(0)
    flattened = [s for s in INTRO_TEXT.split("\n")]
    h, w = window.getmaxyx()
    mid_y = (h // 2) - len(flattened)
    for y, s in enumerate(flattened):
        attr = curses.A_BLINK if len(flattened) - 1 == y else curses.A_NORMAL
        window.addstr(mid_y + y, (w - len(s)) // 2, s, attr)
        time.sleep(0.15)
        window.refresh()
    curses.flushinp()
    window.get_wch()
    window.clear()
