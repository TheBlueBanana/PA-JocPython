from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *
import tkinter as tk
import time
from math import pi, cos, sin
import json
from entitats import *

# CONSTANTS
fps = 1/32
W = 700
H = 700

tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W, height=H) # window
w.pack() # per que computi la finestra com volem

# Punts de visió i del mon
vmin = VPoint(0, 0)
vmax = VPoint(700, 700)
wmin = WPoint(0, 0)
wmax = WPoint(300, 100)

# L'objecte per transformar coords
wv=WorldView(wmin, wmax, vmin, vmax);


# Coordenades del nostre rectangle al mon
rp1 = WPoint(50, 50)
rp2 = WPoint(200, 200)

pv1 = wv.worldToView(rp1);
pv2 = wv.worldToView(rp2);

w.create_rectangle(pv1.x, pv1.y, pv2.x, pv2.y)
w.update();

w.mainloop()