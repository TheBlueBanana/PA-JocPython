import tkinter as tk
import time
import json
import numpy as np
from math import acos

# CONSTANTS

fps = 1/60
W_PANTALLA = 700
H_PANTALLA = 600

f=open("futbol.json", "r", encoding="utf-8")
params = json.load(f)
print("camp" in params.keys())
a = 1
print(params["fps" if a==2 else "min_power"])


# f=open("futbol.json", "r", encoding="utf-8")
# params = json.load(f)
# print(params)
# print(params["camp"])

# tkobj=tk.Tk() # tk object
# w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
# w.pack() # per que computi la finestra com volem

# def key_handler(event):
#     print(event.char, event.keysym, event.keycode)

# tkobj.bind("<Key>", key_handler)

# tkobj.mainloop()
# print("hola")
# while True:
#     time.sleep(2)
#     print("yeah")




'''
resultat 4 ralla

2633 - VICTOR
http://www.r4initiative.com/index.php

'''