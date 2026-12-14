import tkinter as tk
import time
from math import pi, cos, sin
import json
import keyboard 

from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *

from entitats import *
from camp import *

# class Camp:
#     def __init__(self, x1, y1, x2, y2):
#         self.pmin = WPoint(x1, y1)
#         self.pmax = WPoint(x2, y2)

#     def pinta(self, w, wv):
#         p1 = wv.worldToView(self.pmin)
#         p2 = wv.worldToView(self.pmax)
#         w.create_rectangle(p1.x, p1.y, p2.x, p2.y)


# CONSTANTS

fps = 1/60
W_PANTALLA = 700
H_PANTALLA = 600

f=open("futbol.json", "r", encoding="utf-8")
params = json.load(f)
print(params)

tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
w.pack() # per que computi la finestra com volem


wv = WorldView(WPoint(0, 0), WPoint(120, 120), VPoint(0, 0), VPoint(W_PANTALLA, H_PANTALLA))

camp = Camp(params["camp"])

# campP1 = WPoint(100, 100)
# campP2 = WPoint(100+params["camp"]["amplada"], 100 + params["camp"]["alçada"])
# camp = Camp(100, 100, 100+params["camp"]["amplada"], 100 + params["camp"]["alçada"])
# cotxes = [Cotxe(50, 50, 40, 20, 150, 200), Cotxe(200, 50, 40, 20, 100, 150), Cotxe(200, 500, 40, 20, -100, 150), Cotxe(200, 500, 40, 20, 100, -150), Cotxe(200, 50, 40, 20, 120, 0)]

jugadors = [Entitat(10, 10, 2, vx=10, vy=20),Entitat(0, 10, 1, vx=5, vy=-20), Entitat(30, 20, 3, vx=-10, vy=20)]



t0 = time.time()
deltaTime = fps

while True:
    # Calcular moviments
    
    for j in jugadors:
        j.moure(deltaTime, 1);
        for i in jugadors:
            if i == j:
                continue;
            
            if j.is_colliding(i):
                j.compute_collision(i)
            

    # for c in cotxes:
    #     c.x += c.vx*deltaTime
    #     c.y += c.vy*deltaTime
    #     if c.y > H_PANTALLA-c.h or c.y<0:
    #         c.vy = -c.vy
    #     if c.x > W_PANTALLA-c.w or c.x<0:
    #         c.vx = -c.vx
    #     # c.pinta(w)
    
    #Aquest tros de codi mostra l'exemple de com fer anar el teclat. En aquest cas, movem la window del món.
    #És evident que això no s'hauria d'implementar, ja que el teclat servirà per a altres objectius.
    if keyboard.is_pressed("right arrow"):
        wv.translateWindow(2*deltaTime*W_PANTALLA,0)
    if keyboard.is_pressed("left arrow"):
            wv.translateWindow(-2*deltaTime*W_PANTALLA,0)
    if keyboard.is_pressed("up arrow"):
            wv.translateWindow(0,2*deltaTime*W_PANTALLA)
    if keyboard.is_pressed("down arrow"):
            wv.translateWindow(0,-2*deltaTime*W_PANTALLA)



    # Repintar
    w.delete("all")
    camp.pinta(w, wv)

    for j in jugadors:
        j.pinta(w, wv);

    w.create_text(100, 20, text=round(1/(max(fps, deltaTime)), 2))
    w.update()
    
    # Control de fps per evitar l'efecte del lag 
    deltaTime = time.time()-t0
    t0 = time.time()
    time.sleep(max(fps-deltaTime, 0))

# w.mainloop() # el loop de la finestra