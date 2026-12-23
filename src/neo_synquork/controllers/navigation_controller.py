class NavigationController:
    def __init__(self, items: list[str]):
        self.items = items
        self.index = 0
        self.pending_g = False
        self.running = True
        self.selected = None

    def handle_key(self, key: str) -> str | None:
        if key == "r":
            return "refresh"

        if not self.items:
            if key == "q":
                self.running = False
                return "quit"
            return None

        if key == "g":
            if self.pending_g:
                self.index = 0
                self.pending_g = False
            else:
                self.pending_g = True
            return None

        if key != "G":
            self.pending_g = False

        if key in ("j", "DOWN"):
            self.index = min(self.index + 1, len(self.items) - 1)

        elif key in ("k", "UP"):
            self.index = max(self.index - 1, 0)

        elif key == "G":
            self.index = len(self.items) - 1

        elif key in ("ENTER", "l"):
            self.selected = self.items[self.index]
            return "select"

        elif key == "ESC":
            self.selected = None
            return "cancel"

        elif key == "q":
            self.running = False
            return "quit"

        return None
