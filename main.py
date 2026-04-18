import curses
from meow_tui.meow_tui import MeowTUI


def main(stdscr) -> None:
    MeowTUI(stdscr)


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        print("Exited.")
