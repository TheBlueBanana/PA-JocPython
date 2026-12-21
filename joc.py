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
GM = GameManager(params) # TODO Needed?? 
W_PANTALLA = 600
H_PANTALLA = W_PANTALLA*params["zoom"][1]/params["zoom"][0] # conservar aspect ratio

tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
w.pack() # per que computi la finestra com volem


wv = WorldView(WPoint(params["camp"]["punt_inicial"]["x"], params["camp"]["punt_inicial"]["y"]),
                WPoint(params["zoom"][0], params["zoom"][1]), 
                VPoint(0, 0), VPoint(W_PANTALLA, H_PANTALLA))



IM = InputManager("space", "right arrow", "left arrow", "up arrow", "down arrow", "escape")

t0 = time.time()
deltaTime = GameManager.fps

while True:
    # Calcular moviments
    
    maxv = 0
    for j in GameManager.entitats():
        j.moure(deltaTime, params["camp"]["coeficient_fregament"]);
        
        maxv = max(maxv, j.vx**2+j.vy**2)
        
        for i in GameManager.entitats():
            if i == j:
                continue;
            
            if j.is_colliding(i):
                j.compute_collision(i)
                j.moure(deltaTime, params["camp"]["coeficient_fregament"])

        if ((j.pos.x < j.r and j.vx<0) or (j.pos.x > GameManager.camp.params["amplada"] - j.r and j.vx>0)):
             j.vx *= -1
        if (j.pos.y < j.r and j.vy<0) or (j.pos.y > GameManager.camp.params["alçada"] - j.r and j.vy>0):
             j.vy *= -1

    if (maxv < GameManager.params["stop_speed"]) and GameManager.play_state==0:
        GameManager.play_state=1
        GameManager.jugadors[GameManager.selected_player].selected = 1
        print('Ara pots jugar')

        for j in GameManager.entitats():
            j.vx = 0
            j.vy = 0


    # INPUT
    if keyboard.is_pressed("d"):
        wv.translateWindow(20*deltaTime,0)
    if keyboard.is_pressed("a"):
        wv.translateWindow(-20*deltaTime,0)
    if keyboard.is_pressed("w"):
        wv.translateWindow(0,20*deltaTime)
    if keyboard.is_pressed("s"):
        wv.translateWindow(0,-20*deltaTime)
    
    if IM.keyDown("space"):
        if GameManager.play_state == 1:
            print('select direction')
            GameManager.play_state = 2
            GameManager.jugadors[GameManager.selected_player].selected = 2

        elif GameManager.play_state == 2:
            print('select power')
            Jugador.direction = time.time() %2*pi
            GameManager.play_state = 3
            GameManager.jugadors[GameManager.selected_player].selected = 3

        elif GameManager.play_state == 3:
            print('Launched!')
            GameManager.play_state = 0
            GameManager.jugadors[GameManager.selected_player].launch()

    if IM.keyDown("escape"):
        if GameManager.play_state > 1:
            GameManager.play_state-=1
            GameManager.jugadors[GameManager.selected_player].selected = GameManager.play_state

    if IM.keyDown("right arrow") and GameManager.play_state == 1:
        GameManager.jugadors[GameManager.selected_player].selected = 0
        GameManager.selected_player+=1
        GameManager.selected_player = GameManager.selected_player % len(GameManager.jugadors)
        GameManager.jugadors[GameManager.selected_player].selected = 1
    
    if IM.keyDown("left arrow") and GameManager.play_state == 1:
        GameManager.jugadors[GameManager.selected_player].selected = 0
        GameManager.selected_player-=1
        GameManager.selected_player = GameManager.selected_player % len(GameManager.jugadors)
        GameManager.jugadors[GameManager.selected_player].selected = 1



    # REPINTA
    w.delete("all")
    GameManager.camp.pinta(w, wv)

    for j in GameManager.entitats():
        j.pinta(w, wv, deltaTime);

    w.create_text(100, 20, text=f'fps:{round(1/(max(GameManager.fps, deltaTime)), 2)}', width="2c")

    w.update()
    
    # Control de fps per evitar l'efecte del lag 
    deltaTime = time.time()-t0
    t0 = time.time()
    time.sleep(max(GameManager.fps-deltaTime, 0))

# w.mainloop() # el loop de la finestra