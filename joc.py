# Versió 0.2

import tkinter as tk
import tkinter.font as ft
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
from animator import * 

# TODO TODO TODO 
# clean variables
# Millorar marcador
# animació que et digui faltes i tal


f=open("futbol.json", "r", encoding="utf-8")
params = json.load(f)
print(params)

# CONSTANTS
if "W_PANTALLA" not in params.keys():
    W_PANTALLA = 600
else:
    W_PANTALLA = params["W_PANTALLA"]

H_PANTALLA = W_PANTALLA*params["zoom"][1]/params["zoom"][0] # conservar aspect ratio

# per passar al GM
params["W_PANTALLA"] = W_PANTALLA
params["H_PANTALLA"] = H_PANTALLA

# posar constants extras a lloc
constants = {"test_features":True}
for i in constants.keys():
    if not (i in params.keys()):
        params[i] = constants[i]

# assignar constants
for i in params.keys():
    for j in [Jugador]:
        if hasattr(j, i):
            setattr(j, i, params[i]) 

# ara creem el controlador
GM = GameManager(params) 
IM = InputManager("space", "right arrow", "left arrow", "up arrow", "down arrow", "escape", "t")


tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
w.pack() # per que computi la finestra com volem


wv = WorldView(WPoint(params["camp"]["punt_inicial"]["x"], params["camp"]["punt_inicial"]["y"]),
                WPoint(params["zoom"][0], params["zoom"][1]), 
                VPoint(0, 0), VPoint(W_PANTALLA, H_PANTALLA))




t0 = time.time()
deltaTime = GameManager.fps

while True:

    GameManager.run_inputs(IM, wv, deltaTime)

    if GameManager.player_turn == 1 and GameManager.play_state > 0:
        GameManager.tir_maquina(deltaTime)

    if GameManager.params["test_features_on"]:
        GameManager.test_features(IM, deltaTime)

    # Calcular moviments
    GameManager.run_physics(deltaTime)

    GameManager.check_events()


    # REPINTA
    w.delete("all")
    GameManager.camp.pinta(w, wv)

    for j in GameManager.entitats():
        j.pinta(w, wv, deltaTime);

    # w.create_text(100, 20, text=f'fps:{round(1/(max(GameManager.fps, deltaTime)), 2)}', width="2c")
    GameManager.animation.pinta(w, deltaTime)

    w.create_text(W_PANTALLA/2, 30, text = f'{GameManager.score_jugadors} - {GameManager.score_enemics}', font=ft.Font(family='Helvetica',
        size=20, weight='bold'))
    

    w.update()

    
    # Control de fps per evitar l'efecte del lag 
    deltaTime = time.time()-t0
    t0 = time.time()
    time.sleep(max(GameManager.fps-deltaTime, 0))

# w.mainloop() # el loop de la finestra