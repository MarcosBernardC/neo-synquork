from pathlib import Path


class NavigationController:
    def __init__(self, items: list[Path]):
        self.items = items
        self.index = 0
        self.offset = 0
        self.visible_items = 1
        self.pending_g = False
        self.running = True
        self.selected = None

    def set_visible_items(self, count: int) -> None:
        self.visible_items = max(1, count)
        self.ensure_visible()

    def ensure_visible(self) -> None:
        if self.index < self.offset:
            self.offset = self.index

        elif self.index >= self.offset + self.visible_items:
            self.offset = self.index - self.visible_items + 1

        max_offset = max(0, len(self.items) - self.visible_items)
        self.offset = min(self.offset, max_offset)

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
                self.ensure_visible()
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

        self.ensure_visible()
        return None
