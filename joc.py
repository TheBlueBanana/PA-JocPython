# Versió 0.2

import tkinter as tk
import time
from math import pi, cos, sin
import json
import keyboard 
from random import random

from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *

from entitats import *
from camp import *
from inputManager import *
from gameManager import *


f=open("futbol.json", "r", encoding="utf-8")
params = json.load(f)
print(params)

# CONSTANTS
GM = GameManager(params) 
W_PANTALLA = 600
H_PANTALLA = W_PANTALLA*params["zoom"][1]/params["zoom"][0] # conservar aspect ratio

tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
w.pack() # per que computi la finestra com volem


wv = WorldView(WPoint(params["camp"]["punt_inicial"]["x"], params["camp"]["punt_inicial"]["y"]),
                WPoint(params["zoom"][0], params["zoom"][1]), 
                VPoint(0, 0), VPoint(W_PANTALLA, H_PANTALLA))



IM = InputManager("space", "right arrow", "left arrow", "up arrow", "down arrow", "escape", "t")

t0 = time.time()
deltaTime = GameManager.fps

while True:

    
    if keyboard.is_pressed("d"):
        wv.translateWindow(20*deltaTime,0)
    if keyboard.is_pressed("a"):
        wv.translateWindow(-20*deltaTime,0)
    if keyboard.is_pressed("w"):
        wv.translateWindow(0,20*deltaTime)
    if keyboard.is_pressed("s"):
        wv.translateWindow(0,-20*deltaTime)

    if keyboard.is_pressed("i"):
        GameManager.pilota.pos.y += 10*deltaTime
    if keyboard.is_pressed("j"):
        GameManager.pilota.pos.x -= 10*deltaTime
    if keyboard.is_pressed("k"):
        GameManager.pilota.pos.y -= 10*deltaTime
    if keyboard.is_pressed("l"):
        GameManager.pilota.pos.x += 10*deltaTime

    GameManager.run_inputs(IM)

    # Calcular moviments
    GameManager.run_physics(deltaTime)

    GameManager.check_gol()

    # REPINTA
    w.delete("all")
    GameManager.camp.pinta(w, wv)

    for j in GameManager.entitats():
        j.pinta(w, wv, deltaTime);

    w.create_text(100, 20, text=f'fps:{round(1/(max(GameManager.fps, deltaTime)), 2)}', width="2c")
    w.create_text(W_PANTALLA/2, 30, text = f'{GameManager.score_jugadors} - {GameManager.score_enemics}')

    w.update()

    GameManager.reset_turn()
    
    # Control de fps per evitar l'efecte del lag 
    deltaTime = time.time()-t0
    t0 = time.time()
    time.sleep(max(GameManager.fps-deltaTime, 0))

# w.mainloop() # el loop de la finestra