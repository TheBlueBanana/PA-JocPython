import tkinter as tk
import time
from math import pi, cos, sin
import json
from Cotxe import *

# CONSTANTS

fps = 1/32
W = 700
H = 600

f=open("futbol.json", "r", encoding="utf-8")
dades = json.load(f)
print(dades)


tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W, height=H) # window
w.pack() # per que computi la finestra com volem

cotxes = [Cotxe(50, 50, 40, 20, 150, 200), Cotxe(200, 50, 40, 20, 100, 150), Cotxe(200, 500, 40, 20, -100, 150), Cotxe(200, 500, 40, 20, 100, -150), Cotxe(200, 50, 40, 20, 120, 0)]


while True:
    w.delete("all")
    for c in cotxes:
        c.x += c.vx*fps
        c.y += c.vy*fps
        if c.y > H-c.h or c.y<0:
            c.vy = -c.vy
        if c.x > W-c.w or c.x<0:
            c.vx = -c.vx
        c.pinta(w)
    
    # w.create_line(200, 200, 200+100*cos(y*fps), 200+100*sin(y*fps))
    # w.create_line(200, 200, 200+100*cos(y*fps+pi), 200+100*sin(y*fps+pi))
    # y+=100
    w.update()
    time.sleep(fps)

# w.mainloop() # el loop de la finestra