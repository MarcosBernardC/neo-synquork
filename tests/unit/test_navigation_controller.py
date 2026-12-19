import unittest

from neo_synquork.controllers.navigation_controller import (
    NavigationController,
)


class TestNavigationController(unittest.TestCase):

    def setUp(self):
        self.items = ["alpha", "beta", "gamma"]
        self.nav = NavigationController(self.items)

    def test_initial_position(self):
        self.assertEqual(self.nav.index, 0)

    def test_move_down(self):
        self.nav.handle_key("j")
        self.assertEqual(self.nav.index, 1)

    def test_move_up(self):
        self.nav.index = 2
        self.nav.handle_key("k")
        self.assertEqual(self.nav.index, 1)

    def test_down_boundary(self):
        self.nav.index = 2
        self.nav.handle_key("j")
        self.assertEqual(self.nav.index, 2)

    def test_up_boundary(self):
        self.nav.handle_key("k")
        self.assertEqual(self.nav.index, 0)

    def test_arrow_navigation(self):
        self.nav.handle_key("DOWN")
        self.assertEqual(self.nav.index, 1)

        self.nav.handle_key("UP")
        self.assertEqual(self.nav.index, 0)

    def test_gg_goes_to_first(self):
        self.nav.index = 2
        self.nav.handle_key("g")
        self.nav.handle_key("g")
        self.assertEqual(self.nav.index, 0)

    def test_G_goes_to_last(self):
        self.nav.handle_key("G")
        self.assertEqual(self.nav.index, 2)

    def test_enter_selects_item(self):
        self.nav.index = 1
        action = self.nav.handle_key("ENTER")

        self.assertEqual(action, "select")
        self.assertEqual(self.nav.selected, "beta")

    def test_escape_cancels(self):
        self.nav.selected = "alpha"
        action = self.nav.handle_key("ESC")

        self.assertEqual(action, "cancel")
        self.assertIsNone(self.nav.selected)

    def test_quit(self):
        action = self.nav.handle_key("q")

        self.assertEqual(action, "quit")
        self.assertFalse(self.nav.running)

    def test_empty_list(self):
        nav = NavigationController([])
        nav.handle_key("j")
        self.assertEqual(nav.index, 0)


if __name__ == "__main__":
    unittest.main()
