import tkinter as tk
import time
from math import pi, cos, sin
import json
import keyboard
# import keyboard

from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *

from Cotxe import *

class Camp:
    def __init__(self, x1, y1, x2, y2):
        self.pmin = WPoint(x1, y1)
        self.pmax = WPoint(x2, y2)

    def pinta(self, w, wv):
        p1 = wv.worldToView(self.pmin)
        p2 = wv.worldToView(self.pmax)
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)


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


wv = WorldView(WPoint(0, 0), WPoint(1200, 700), VPoint(0, 0), VPoint(W_PANTALLA, H_PANTALLA))

# campP1 = WPoint(100, 100)
# campP2 = WPoint(100+params["camp"]["amplada"], 100 + params["camp"]["alçada"])
camp = Camp(100, 100, 100+params["camp"]["amplada"], 100 + params["camp"]["alçada"])

cotxes = [Cotxe(50, 50, 40, 20, 150, 200), Cotxe(200, 50, 40, 20, 100, 150), Cotxe(200, 500, 40, 20, -100, 150), Cotxe(200, 500, 40, 20, 100, -150), Cotxe(200, 50, 40, 20, 120, 0)]


t0 = time.time()

while True:
    # Calcular moviments
    

    for c in cotxes:
        c.x += c.vx*fps
        c.y += c.vy*fps
        if c.y > H_PANTALLA-c.h or c.y<0:
            c.vy = -c.vy
        if c.x > W_PANTALLA-c.w or c.x<0:
            c.vx = -c.vx
        # c.pinta(w)
    
    #Aquest tros de codi mostra l'exemple de com fer anar el teclat. En aquest cas, movem la window del món.
    #És evident que això no s'hauria d'implementar, ja que el teclat servirà per a altres objectius.
    if keyboard.is_pressed("right arrow"):
        wv.translateWindow(10,0)
    if keyboard.is_pressed("left arrow"):
            wv.translateWindow(-10,0)
    if keyboard.is_pressed("up arrow"):
            wv.translateWindow(0,10)
    if keyboard.is_pressed("down arrow"):
            wv.translateWindow(0,-10)



    # Repintar
    w.delete("all")
    camp.pinta(w, wv)

    for c in cotxes:
        c.pinta(w);

    w.update()
    
    # Control de fps per evitar l'efecte del lag 
    t1 = time.time()
    time.sleep(max(fps-(t1-t0), 0))
    t0 = time.time()

# w.mainloop() # el loop de la finestra