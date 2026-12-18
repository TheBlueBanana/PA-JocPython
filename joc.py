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

#TODO meter en archivo
class InputManager:
    def __init__(self, *keys):
        self.keys = {}
        for i in keys:
            self.keys[i] = False

    def keyDown(self, key):
        if keyboard.is_pressed(key):
            if not self.keys[key]:
                self.keys[key] = True
                return True
        else:
            self.keys[key] = False

        return False
        


# CONSTANTS

f=open("futbol.json", "r", encoding="utf-8")
params = json.load(f)
print(params)

fps = 1/60
W_PANTALLA = params["zoom"][0]*5
H_PANTALLA = params["zoom"][1]*5

tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
w.pack() # per que computi la finestra com volem


wv = WorldView(WPoint(params["camp"]["punt_inicial"]["x"], params["camp"]["punt_inicial"]["x"]),
                WPoint(params["camp"]["amplada"], params["camp"]["alçada"]), VPoint(0, 0), VPoint(W_PANTALLA, H_PANTALLA))

camp = Camp(params["camp"])
Jugador.direction_w_speed = params["direction_w_speed"]
Jugador.max_power = params["max_power"]
Jugador.min_power = params["min_power"]

# campP1 = WPoint(100, 100)
# campP2 = WPoint(100+params["camp"]["amplada"], 100 + params["camp"]["alçada"])
# camp = Camp(100, 100, 100+params["camp"]["amplada"], 100 + params["camp"]["alçada"])
# cotxes = [Cotxe(50, 50, 40, 20, 150, 200), Cotxe(200, 50, 40, 20, 100, 150), Cotxe(200, 500, 40, 20, -100, 150), Cotxe(200, 500, 40, 20, 100, -150), Cotxe(200, 50, 40, 20, 120, 0)]

pilota = Entitat(camp.params["amplada"]/2, camp.params["alçada"]/2, params["radi_pilota"], color="lightblue")
# jugadors =  [Jugador(params["camp"]["amplada"]/2, params["camp"]["alçada"]/6, params["equips"]["radi_jugador"], color=params["equips"]["equip1"]["color"])]
# enemics = []
jugadors =  [Jugador(10, 10, 2, vx=10, vy=20),Jugador(0, 10, 1, vx=5, vy=-20), Jugador(30, 20, 3, vx=-10, vy=20), Jugador(80, 20, 3, vx=-10, vy=20),  Jugador(30, 50, 2, vx=-10, vy=20)]
enemics = [Jugador(40, 50, 2, vx=10, vy=20)]
entitats = lambda: jugadors + enemics + [pilota];

selected_player = 0
player_turn = 0 # 0 player 1 machine # TODO
play_state = 0 
# 0: wait
# 1: select player
# 2: set direction
# 3: set power

inputManager = InputManager("space", "right arrow", "left arrow", "up arrow", "down arrow", "escape")

t0 = time.time()
deltaTime = fps

while True:
    # Calcular moviments
    
    maxv = 0;
    for j in entitats():
        j.moure(deltaTime, params["camp"]["coeficient_fregament"]);
        
        maxv = max(maxv, j.vx**2+j.vy**2)
        
        for i in entitats():
            if i == j:
                continue;
            
            if j.is_colliding(i):
                j.compute_collision(i)
                j.moure(deltaTime, params["camp"]["coeficient_fregament"])

        if ((j.pos.x < j.r and j.vx<0) or (j.pos.x > camp.params["amplada"] - j.r and j.vx>0)):
             j.vx = -1*j.vx
        if (j.pos.y < j.r and j.vy<0) or (j.pos.y > camp.params["alçada"] - j.r and j.vy>0):
             j.vy = -1*j.vy

    if (maxv < params["stop_speed"]) and play_state==0:
        play_state=1
        jugadors[selected_player].selected = 1
        print('Ara pots jugar')


    # INPUT
    if keyboard.is_pressed("d"):
        wv.translateWindow(20*deltaTime,0)
    if keyboard.is_pressed("a"):
        wv.translateWindow(-20*deltaTime,0)
    if keyboard.is_pressed("w"):
        wv.translateWindow(0,20*deltaTime)
    if keyboard.is_pressed("s"):
        wv.translateWindow(0,-20*deltaTime)
    
    if inputManager.keyDown("space"):
        if play_state == 1:
            print('select direction')
            play_state = 2
            jugadors[selected_player].selected = 2

        elif play_state == 2:
            print('select power')
            Jugador.direction = time.time() %2*pi
            play_state = 3
            jugadors[selected_player].selected = 3

        elif play_state == 3:
            print('Launched!')
            play_state = 0
            jugadors[selected_player].launch()

    if inputManager.keyDown("escape"):
        if play_state > 1:
            play_state-=1
            jugadors[selected_player].selected = play_state

    if inputManager.keyDown("right arrow") and play_state == 1:
        jugadors[selected_player].selected = 0
        selected_player+=1
        selected_player = selected_player % len(jugadors)
        jugadors[selected_player].selected = 1
    
    if inputManager.keyDown("left arrow") and play_state == 1:
        jugadors[selected_player].selected = 0
        selected_player-=1
        selected_player = selected_player % len(jugadors)
        jugadors[selected_player].selected = 1



    # Repintar
    w.delete("all")
    camp.pinta(w, wv)

    for j in entitats():
        j.pinta(w, wv, deltaTime);

    w.create_text(100, 20, text=f'fps:{round(1/(max(fps, deltaTime)), 2)}', width="2c")
    w.update()
    
    # Control de fps per evitar l'efecte del lag 
    deltaTime = time.time()-t0
    t0 = time.time()
    time.sleep(max(fps-deltaTime, 0))

# w.mainloop() # el loop de la finestra