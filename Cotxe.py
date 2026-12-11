from math import pi, sqrt

class Cotxe:
    def __init__(self, x, y, w, h, vx=0, vy=0):
        self.x, self.y, self.w, self.h, self.vx, self.vy= x, y, w, h, vx, vy

    def pinta(self, w):
        w.create_rectangle(self.x, self.y, self.x + self.w, self.y+self.h)
        
class Entitat:
    def __init__(self, x, y, r, color="blue", vx=0, vy=0):
        self.x, self.y, self.r, self.color, self.vx, self.vy = x, y, r, color, vx, vy

    def is_colliding(self, other):
        return self.distance(other) <= (self.r + other.r)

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
    def moure(self):
        self.x += self.vx
        self.y += self.vy
        
    def area(self):
        return self.r*self.r*pi
    
    def distance(self, other):
        return sqrt((self.x-other.x)**2 + (self.y-other.y)**2)

    def pinta(self, w):
        w.create_oval(self.x-self.r, self.y+self.r, self.x + self.r, self.y-self.r)







