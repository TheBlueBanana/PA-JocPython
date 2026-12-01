class Cotxe:
    def __init__(self, x, y, w, h, vx=0, vy=0):
        self.x, self.y, self.w, self.h, self.vx, self.vy= x, y, w, h, vx, vy

    def pinta(self, w):
        w.create_rectangle(self.x, self.y, self.x + self.w, self.y+self.h)