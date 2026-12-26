from math import pi, sqrt, sin, cos
import time 
import tkinter as tk

from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *

# from gameManager import *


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
        
        if self.distance(other) < (self.r + other.r):
            nx = self.pos.x-other.pos.x
            ny = self.pos.y-other.pos.y
            module = sqrt(nx**2 + ny**2)

            try:
                self.pos.x = other.pos.x + nx*(self.r + other.r)/module
                self.pos.y = other.pos.y + ny*(self.r + other.r)/module
            except:
                print(f'ERROR: Module = 0')
                self.pos.x = other.pos.x + nx*(self.r + other.r)
                self.pos.y = other.pos.y + ny*(self.r + other.r)

        import numpy as np
        areaSelf = self.area()
        areaOther = other.area()
        s = areaSelf + areaOther

        v1 = np.array([self.vx, self.vy])
        v2 = np.array([other.vx, other.vy])
        x1 = np.array([self.pos.x, self.pos.y])
        x2 = np.array([other.pos.x, other.pos.y])
        dx = x1-x2

        v1f = v1 - sum((v1-v2)*dx)*dx*2*areaOther/(s*sum(dx*dx))
        v2f = v2 - sum((v1-v2)*dx)*(-dx)*2*areaSelf/(s*sum(dx*dx))


        self.vx = v1f[0]
        self.vy = v1f[1]
        other.vx = v2f[0]
        other.vy = v2f[1]
 
    def moure(self, detlaTime, friction=1):
        self.pos.x += self.vx*detlaTime
        self.pos.y += self.vy*detlaTime
        
        self.vx *= 1-friction*detlaTime
        self.vy *= 1-friction*detlaTime

        
    def area(self):
        return self.r*self.r*pi
    
    def distance(self, other):
        return sqrt((self.pos.x-other.pos.x)**2 + (self.pos.y-other.pos.y)**2)

    def stop(self):
        self.vx = 0
        self.vy = 0

    def pinta(self, w, wv, deltaTime=0):
        try:
            p1 = wv.worldToView(VPoint(self.pos.x-self.r, self.pos.y+self.r))
            p2 = wv.worldToView(VPoint(self.pos.x + self.r, self.pos.y-self.r))
            w.create_oval(p1.x, p1.y, p2.x, p2.y, fill=self.color, width=0)
        except:
            print('A')
            print(self.pos.x)
            print(self.pos.y)
            print(self.r)
class Jugador(Entitat):
    direction_w_speed = 1
    power_w_speed = 5
    max_power = 50
    min_power = 20
    direction = -1
    power = 0

    def __init__(self, x, y, r, color="blue", vx=0, vy=0):
        self.pos = WPoint(x, y)
        self.r, self.color, self.vx, self.vy = r, color, vx, vy
        super().__init__(x, y, r, color, vx, vy)
        self.selected = 0 # 0: unselected, 1: selection, 2: direction, 3: power

    def pinta(self, w, wv, deltaTime=0):
        super().pinta(w, wv, deltaTime)

        if self.selected > 0:
            f = (1+sin(time.time()*4)/15) if self.selected == 1 else 1
            p1 = wv.worldToView(VPoint(self.pos.x-self.r*f, self.pos.y+self.r*f))
            p2 = wv.worldToView(VPoint(self.pos.x + self.r*f, self.pos.y-self.r*f))

            w.create_oval(p1.x, p1.y, p2.x, p2.y, fill=None, outline="red", width=2)

            if self.selected > 1:
                f = time.time()%2*pi if self.selected==2 else Jugador.direction
                f*= Jugador.direction_w_speed
                l = 1.5 + self.r

                if self.selected == 3:
                    l = (sin(time.time()*Jugador.power_w_speed) + 1)/2.5 + 1.5 + self.r
                if Jugador.power != 0:
                    l = (sin(Jugador.power*Jugador.power_w_speed) + 1)/2.5 + 1.5 + self.r

                # p = 2.5 if self.selected ==2 else time.time()%(2) + 2
                p1 = wv.worldToView(VPoint(self.pos.x + self.r*cos(f), self.pos.y+self.r*sin(f)))
                p2 = wv.worldToView(VPoint(self.pos.x + l*cos(f), self.pos.y+l*sin(f)))
                w.create_line(p1.x, p1.y, p2.x, p2.y, arrow=tk.LAST)


    def launch(self):
        self.vx += (Jugador.min_power+(Jugador.max_power-Jugador.min_power)*(sin(Jugador.power*Jugador.power_w_speed) + 1)/2)*cos(Jugador.direction*Jugador.direction_w_speed)
        self.vy += (Jugador.min_power+(Jugador.max_power-Jugador.min_power)*(sin(Jugador.power*Jugador.power_w_speed) + 1)/2)*sin(Jugador.direction*Jugador.direction_w_speed)
        self.selected = 0
        Jugador.direction = -1
        Jugador.power = 0

    def compute_collision(self, other):
        from gameManager import GameManager
        if isinstance(other, Pilota):
            # other.tocada_torn = True
            other.ultim_toc = self
        elif isinstance(other, Jugador) and (GameManager.pilota.ultim_toc is None):
            print('FALTA') # TODO
        super().compute_collision(other)

class Pilota(Entitat):
    def __init__(self, x, y, r, color="blue", vx=0, vy=0):
        super().__init__(x, y, r, color, vx, vy)
        # self.tocada_torn = False
        self.ultim_toc = None

    def compute_collision(self, other):
        # self.tocada_torn = True
        self.ultim_toc = other

        super().compute_collision(other)
