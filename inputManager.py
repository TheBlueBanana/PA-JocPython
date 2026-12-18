import keyboard


class InputManager:
    def __init__(self, *keys):
        self.keys = {}
        for i in keys:
            self.keys[i] = False

    def keyDown(self, key):
        if keyboard.is_pressed(key):
            if not self.keys[key]:
                self.keys[key] = True
                return True
        else:
            self.keys[key] = False

        return False