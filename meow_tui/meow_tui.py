from __future__ import annotations
from meow_tui.curses_helpers import draw_rounded_border
import curses
from .startup_intro import startup
from robinhood import Robinhood


class MeowTUI:
    def __init__(self, stdscr: curses.window, skip_intro: bool = False) -> None:
        self.active_windows: list[list[SubWindow]] = [[]]
        self.meow_hood = Robinhood()
        self.main_window: curses.window = stdscr
        self.max_y, self.max_x = self.main_window.getbegyx()
        self.selected_row: int = 0
        self.selected_col: int = 0
        self.set_up(skip_intro)
        self.main_loop()

    def set_up(self, skip_intro: bool) -> None:
        if not skip_intro:
            startup(self.main_window)
        self.add_window(title="Menu")

    def main_loop(self) -> None:
        while True:
            curses.doupdate()

    def select_window(self, window: SubWindow) -> None:
        pass

    def on_main_window_resize(self) -> None:
        self.max_y, self.max_x = self.main_window.getmaxyx()

    def add_window(self, title: str = "") -> None:
        win = curses.newwin(0, 0)
        new_window = SubWindow(win, title)
        new_window.add_text(new_window.__class__.__name__)
        self.active_windows[self.selected_row].append(new_window)
        self.resize_all_windows()

    def resize_all_windows(self) -> None:
        self.on_main_window_resize()
        subwin_max_y = self.max_y // len(self.active_windows)
        for y, row in enumerate(self.active_windows):
            len_row = len(row)
            subwin_max_x = self.max_x // len_row
            mov_y = y * subwin_max_y
            for x, col in enumerate(row):
                mov_x = x * subwin_max_x
                col.resize_window(subwin_max_y, subwin_max_x, mov_y, mov_x)


class SubWindow:
    def __init__(self, window: curses.window, title: str = "") -> None:
        self.window = window
        self.title = title
        self.text_body: list[str] = []

    def add_text(self, text: str, y: int = 0, x: int = 0) -> None:
        self.text_body.append(text)
        self.window.addstr(y, x, text)
        self.window.noutrefresh()

    def resize_window(self, y: int, x: int, mov_y: int, mov_x: int) -> None:
        self.window.erase()
        self.window.resize(y, x)
        self.window.mvwin(mov_y, mov_x)
        draw_rounded_border(self.window, title=self.title)
        self.window.noutrefresh()
