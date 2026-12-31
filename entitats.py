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
        return self.distance(other) < (self.r + other.r)

    # computem la col·lisió tenint en compte moments d'inèrcia 
    def compute_collision(self, other):
        
        self.move_away_from(other, self.r + other.r)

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

    def move_away_from(self, other, dist):
        if self.distance(other) < dist:
            nx = self.pos.x-other.pos.x
            ny = self.pos.y-other.pos.y
            module = sqrt(nx**2 + ny**2)

            try:
                self.pos.x = other.pos.x + nx*dist/module
                self.pos.y = other.pos.y + ny*dist/module
            except:
                print(f'ERROR: Module = 0')
                self.pos.x = other.pos.x + nx*dist
                self.pos.y = other.pos.y + ny*dist
class Jugador(Entitat):
    circle_animation_speed = 3.1415
    direction_w_speed = 1
    throw_arrow_length = 2
    power_arrow_length_var = 0.5
    power_w_speed = 5
    max_power = 50
    min_power = 20

    falta_dist_jug=2
    falta_dist_pilota=1

    direction = -1
    power = 0

    def __init__(self, x, y, r, color="blue", vx=0, vy=0): 
        super().__init__(x, y, r, color, vx, vy)
        self.selected = 0 # 0: unselected, 1: selection, 2: direction, 3: power

    def pinta(self, w, wv, deltaTime=0):
        super().pinta(w, wv, deltaTime)

        if self.selected > 0: 
            p1 = wv.worldToView(WPoint(self.pos.x-self.r, self.pos.y+self.r))
            p2 = wv.worldToView(WPoint(self.pos.x + self.r, self.pos.y-self.r))

            w.create_oval(p1.x, p1.y, p2.x, p2.y, fill=None, outline="red", width=2.5 + sin(time.time()*Jugador.circle_animation_speed)/2)

            if self.selected > 1:
                f = (time.time() if self.selected==2 else Jugador.direction)*Jugador.direction_w_speed

                l = Jugador.throw_arrow_length + self.r

                pw = Jugador.power if (Jugador.power != 0) else time.time()
                if Jugador.power != 0 or self.selected == 3:
                    l = (sin(pw*Jugador.power_w_speed) + 1)*Jugador.throw_arrow_length*Jugador.power_arrow_length_var/2  + Jugador.throw_arrow_length + self.r
 
                p1 = wv.worldToView(WPoint(self.pos.x + self.r*cos(f), self.pos.y+self.r*sin(f)))
                p2 = wv.worldToView(WPoint(self.pos.x + l*cos(f), self.pos.y+l*sin(f)))
                w.create_line(p1.x, p1.y, p2.x, p2.y, arrow=tk.LAST)


    def launch(self):
        pw = (Jugador.min_power+(Jugador.max_power-Jugador.min_power)*(sin(Jugador.power*Jugador.power_w_speed) + 1)/2)
        self.vx += pw*cos(Jugador.direction*Jugador.direction_w_speed)
        self.vy += pw*sin(Jugador.direction*Jugador.direction_w_speed)
        self.selected = 0
        Jugador.direction = -1
        Jugador.power = 0

    def compute_collision(self, other):
        super().compute_collision(other)
        
        from gameManager import GameManager
        if isinstance(other, Pilota): 
            other.ultim_toc = self
        elif isinstance(other, Jugador) and (GameManager.pilota.ultim_toc is None) and not ((other in GameManager.jugadors and self in GameManager.jugadors) or (other in GameManager.enemics and self in GameManager.enemics)):
            print('FALTA')
            if GameManager.player_turn == 1: # girat perquè el torn es passa en fer el llançament, no en parar
                en = self if self in GameManager.enemics else other
                GameManager.falta(en)
            else:
                jug = self if self in GameManager.jugadors else other
                GameManager.falta(jug)


            

class Pilota(Entitat):
    def __init__(self, x, y, r, color="blue", vx=0, vy=0):
        super().__init__(x, y, r, color, vx, vy)
        # self.tocada_torn = False
        self.ultim_toc = None

    def compute_collision(self, other):
        # self.tocada_torn = True
        self.ultim_toc = other

        other.compute_collision(self)
