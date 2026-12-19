import select
import sys
import termios
import tty


ARROW_KEYS = {
    "A": "UP",
    "B": "DOWN",
    "C": "RIGHT",
    "D": "LEFT",
}


class Terminal:
    def __enter__(self):
        self.fd = sys.stdin.fileno()
        self.old_settings = termios.tcgetattr(self.fd)
        tty.setraw(self.fd)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        termios.tcsetattr(
            self.fd,
            termios.TCSADRAIN,
            self.old_settings,
        )
        sys.stdout.write("\033[?25h\033[0m\r\n")
        sys.stdout.flush()

    def read_key(self) -> str:
        char = sys.stdin.read(1)

        if char == "\x1b":
            if not select.select([sys.stdin], [], [], 0.03)[0]:
                return "ESC"

            second = sys.stdin.read(1)

            if second != "[":
                return "ESC"

            third = sys.stdin.read(1)
            return ARROW_KEYS.get(third, "ESC")

        if char in ("\r", "\n"):
            return "ENTER"

        if char == "\x03":
            return "q"

        return char

    @staticmethod
    def clear():
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()
