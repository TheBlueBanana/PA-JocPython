import time
from gameManager import *


class timeManager:
    def __init__(self):
        self.t0 = time.time()

    def frame_end(self):
        deltaTime = time.time()-self.t0
        self.t0 = time.time()
        time.sleep(max(GameManager.fps-deltaTime, 0))
        return deltaTime
