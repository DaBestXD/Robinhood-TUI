import curses
import sys
from .constants import (
    BOX_HLINE,
    BOX_BOTTOM_LEFT,
    BOX_VLINE,
    BOX_TOP_RIGHT,
    BOX_TOP_LEFT,
    BOX_BOTTOM_RIGHT,
    TERM,
)


def draw_rounded_border(
    window: curses.window,
    title: str = "",
    attr: int = curses.A_NORMAL,
) -> None:
    """Draw a rounded border for a window"""
    h, w = window.getmaxyx()
    # Unicode chars do not work with hline and vline functions
    # Add str is needed
    for x in range(0, w - 1):
        window.addstr(0, x, BOX_HLINE, attr)
        window.addstr(h - 1, x, BOX_HLINE, attr)
    for y in range(0, h - 1):
        window.addstr(y, 0, BOX_VLINE, attr)
        window.addstr(y, w - 1, BOX_VLINE, attr)
    # This got to be the most asinine bug I've encountered
    # this does extra work but idc cause these entire thing
    # is completely stupid
    if TERM == "xterm-kitty" and sys.platform == "darwin":
        window.attron(attr)
        window.box()
        window.attroff(attr)
    window.addstr(0, 0, BOX_TOP_LEFT, attr)
    window.addstr(0, w - 1, BOX_TOP_RIGHT, attr)
    window.addstr(0, w - 1, BOX_TOP_RIGHT, attr)
    window.addstr(h - 1, 0, BOX_BOTTOM_LEFT, attr)
    try:
        # curses moment
        window.addstr(h - 1, w - 1, BOX_BOTTOM_RIGHT)
    except curses.error:
        pass
    if title:
        window.addstr(0, (w - len(title)) // 2, title, attr)
