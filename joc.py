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
from timeManager import *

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
constants = {"fps": 60,
    "cam_speed": 60,
    "test_features_on":True,
    "stop_speed":2,
    
    "circle_animation_speed": 4,
    "direction_w_speed": 4,
    "throw_arrow_length" : 3,
    "power_arrow_length_var" : 1.6,
    "power_w_speed":3,
    "max_power":45,
    "min_power":10,

    "falta_dist_jug":4.5,
    "falta_dist_pilota":2.5,

    "stadium_buffer":2.5,
    "fora_dist":2.5,
    "torn_maquina_delay":2,
    "enemy_dir_error": 0.1,
    "enemy_rand_select": 0.5,
    "enemy_rand_power": 0.1,

    "text_anim_speed":1.2}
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
IM = InputManager("space", "right arrow", "left arrow", "up arrow", "down arrow", "escape", "t", "r")


tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
w.pack() # per que computi la finestra com volem


wv = WorldView(WPoint(params["camp"]["punt_inicial"]["x"], params["camp"]["punt_inicial"]["y"]),
                WPoint(params["zoom"][0], params["zoom"][1]), 
                VPoint(0, 0), VPoint(W_PANTALLA, H_PANTALLA))

wv.translateWindow(-GameManager.params["equips"]["radi_jugador"]*GameManager.params["stadium_buffer"], - GameManager.params["equips"]["radi_jugador"]*GameManager.params["stadium_buffer"])

TM = timeManager()
deltaTime = GameManager.fps

while True:

    GameManager.run_inputs(IM, wv, deltaTime)

    if GameManager.player_turn == 1 and GameManager.play_state > 0:
        GameManager.tir_maquina(deltaTime)


    GameManager.run_physics(deltaTime)

    GameManager.check_events()

    GameManager.repinta(w, wv, deltaTime)
    
    # Control de fps per evitar l'efecte del lag 
    deltaTime = TM.frame_end()
    

# w.mainloop() # el loop de la finestra