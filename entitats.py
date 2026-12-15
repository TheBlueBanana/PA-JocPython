from math import pi, sqrt

from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *


class Cotxe:
    def __init__(self, x, y, w, h, vx=0, vy=0):
        self.pos.x, self.pos.y, self.w, self.h, self.vx, self.vy= x, y, w, h, vx, vy

    def pinta(self, w):
        w.create_rectangle(self.pos.x, self.pos.y, self.pos.x + self.w, self.pos.y+self.h)
        
class Entitat:
    def __init__(self, x, y, r, color="blue", vx=0, vy=0):
        self.pos = WPoint(x, y)
        self.r, self.color, self.vx, self.vy = r, color, vx, vy

    def is_colliding(self, other):
        if self.distance(other) > (self.r + other.r):
            return False

         # TODO acabar edge cases
        
        return  True

    # computem la col·lisió tenint en compte moments d'inèrcia 
    def compute_collision(self, other):
        areaSelf = self.area()
        areaOther = other.area()
        s = areaSelf + areaOther
        
        vxS = self.vx*(areaSelf-areaOther)/s + other.vx*2*areaOther/s
        vxO = self.vx*2*areaSelf/s + other.vx*(areaOther-areaSelf)/s
        
        vyS = self.vy*(areaSelf-areaOther)/s + other.vy*2*areaOther/s
        vyO = self.vy*2*areaSelf/s + other.vy*(areaOther-areaSelf)/s

        self.vx = vxS
        self.vy = vyS
        other.vx = vxO
        other.vy = vyO

    ### TODO afegir fregament
    def moure(self, detlaTime, friction=1):
        self.pos.x += self.vx*detlaTime
        self.pos.y += self.vy*detlaTime
        
        self.vx *= 1-friction*detlaTime
        self.vy *= 1-friction*detlaTime

        
    def area(self):
        return self.r*self.r*pi
    
    def distance(self, other):
        return sqrt((self.pos.x-other.pos.x)**2 + (self.pos.y-other.pos.y)**2)

    def pinta(self, w, wv):
        p1 = wv.worldToView(VPoint(self.pos.x-self.r, self.pos.y+self.r))
        p2 = wv.worldToView(VPoint(self.pos.x + self.r, self.pos.y-self.r))
        w.create_oval(p1.x, p1.y, p2.x, p2.y, fill=self.color)

class Jugador(Entitat):
    def __init__(self, x, y, r, color="blue", vx=0, vy=0):
        self.pos = WPoint(x, y)
        self.r, self.color, self.vx, self.vy = r, color, vx, vy
        super().__init__(x, y, r, color, vx, vy)
        self.selected = False

    def pinta(self, w, wv):
        super().pinta(w, wv)
        if self.selected:
            p1 = wv.worldToView(VPoint(self.pos.x-self.r, self.pos.y+self.r))
            p2 = wv.worldToView(VPoint(self.pos.x + self.r, self.pos.y-self.r))

            w.create_oval(p1.x, p1.y, p2.x, p2.y, fill=None, outline="red", width=4)





