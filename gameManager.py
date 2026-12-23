import keyboard
from entitats import *
from camp import *
from inputManager import *

from math import ceil

from random import random


class GameManager:
    params = None
    fps = 1/60

    camp = None;
    pilota = None;
    
    jugadors =  []
    enemics = []
    entitats = lambda: GameManager.jugadors + GameManager.enemics + [GameManager.pilota];

    selected_player = 0
    player_turn = 0 # 0 player 1 machine # TODO
    play_state = 0 
    # 0: wait
    # 1: select player
    # 2: set direction
    # 3: set power

    score_jugadors = 0
    score_enemics = 0
    
    pilota_tocada = False

    def __init__(self, params):
        GameManager.params = params

        GameManager.camp = Camp(params["camp"])
        
        GameManager.initializePlayers()

        # Jugador.direction_w_speed = params["direction_w_speed"]
        # Jugador.max_power = params["max_power"]
        # Jugador.min_power = params["min_power"]
    

        return;    

    @staticmethod
    def initializePlayers():
        GameManager.jugadors = []        
        GameManager.enemics= []
                        
        GameManager.jugadors.append(Jugador(GameManager.params["camp"]["amplada"]/2, GameManager.params["camp"]["area_petita"]["alçada"]/2, GameManager.params["equips"]["radi_jugador"],color=GameManager.params["equips"]["equip1"]["color"]))

        njug = GameManager.params["equips"]["num_jugadors"]-1
        gaps = ceil(njug/2)
        dist_jug = GameManager.params["camp"]["amplada"]/(gaps+1)
        dist_jug_2 = GameManager.params["camp"]["amplada"]/gaps
        for i in range(gaps):
            GameManager.jugadors.append(Jugador(dist_jug*(i+1), GameManager.params["camp"]["alçada"]/6, GameManager.params["equips"]["radi_jugador"],color=GameManager.params["equips"]["equip1"]["color"]))
            if (njug % 2 == 0):
                GameManager.jugadors.append(Jugador(dist_jug*(i+1), 2*GameManager.params["camp"]["alçada"]/6, GameManager.params["equips"]["radi_jugador"], color=GameManager.params["equips"]["equip1"]["color"]))
            elif i < gaps-1:
                GameManager.jugadors.append(Jugador(dist_jug_2*(i+1), 2*GameManager.params["camp"]["alçada"]/6, GameManager.params["equips"]["radi_jugador"], color=GameManager.params["equips"]["equip1"]["color"]))

        GameManager.enemics = [Jugador(i.pos.x, GameManager.params["camp"]["alçada"] - i.pos.y,  GameManager.params["equips"]["radi_jugador"], color=GameManager.params["equips"]["equip2"]["color"]) for i in GameManager.jugadors]
        GameManager.pilota = Pilota(GameManager.camp.params["amplada"]/2, GameManager.camp.params["alçada"]/2, GameManager.params["radi_pilota"], color="lightblue")


    @staticmethod
    def run_physics(deltaTime):
        maxv = 0
        for j in GameManager.entitats():
            j.moure(deltaTime, GameManager.params["camp"]["coeficient_fregament"]);
            
            maxv = max(maxv, j.vx**2+j.vy**2)
            
            for i in GameManager.entitats():
                if i == j:
                    continue;
                
                if j.is_colliding(i):
                    j.compute_collision(i)
                    j.moure(deltaTime, GameManager.params["camp"]["coeficient_fregament"])

            if (j == GameManager.pilota): continue;
            if ((j.pos.x < j.r and j.vx<0) or (j.pos.x > GameManager.camp.params["amplada"] - j.r and j.vx>0)):
                    j.vx *= -1
            if (j.pos.y < j.r and j.vy<0) or (j.pos.y > GameManager.camp.params["alçada"] - j.r and j.vy>0):
                    j.vy *= -1
    
        if (maxv < GameManager.params["stop_speed"]) and GameManager.play_state==0:
            # GameManager.pilota.tocada_torn = False
            GameManager.pilota.ultim_toc = None
            GameManager.play_state=1
            GameManager.jugadors[GameManager.selected_player].selected = 1
            print('Ara pots jugar')
    
            for j in GameManager.entitats():
                j.stop()

    # gol, fora, corner, etc
    @staticmethod
    def check_events():

        # gol
        if (GameManager.pilota.pos.x < (GameManager.params["camp"]["amplada"] + GameManager.params["camp"]["porteria"]["amplada"])/2) and (GameManager.pilota.pos.x > (GameManager.params["camp"]["amplada"] - GameManager.params["camp"]["porteria"]["amplada"])/2):
            if GameManager.pilota.pos.y > GameManager.params["equips"]["equip1"]["ataca_a_porteria"]:
                GameManager.score_jugadors += 1
                GameManager.initializePlayers()
                print("GOOL")
            elif GameManager.pilota.pos.y < GameManager.params["equips"]["equip2"]["ataca_a_porteria"]:
                GameManager.score_enemics += 1
                GameManager.initializePlayers()
                print("GOOL")

        # fora lateral
        if GameManager.pilota.pos.x < 0:
            print("fora esquerra")
            GameManager.pilota.pos.x = 0
            GameManager.pilota.stop()
            
            p = GameManager.get_furthest_player()
            p.pos.x = -2*GameManager.params["equips"]["radi_jugador"]
            p.pos.y = GameManager.pilota.pos.y
            p.stop()
            
        elif GameManager.pilota.pos.x > GameManager.params["camp"]["amplada"]:
            print("fora dret")
            GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]
            GameManager.pilota.stop()

            p = GameManager.get_furthest_player()
            p.pos.x = GameManager.params["camp"]["amplada"] + 2*GameManager.params["equips"]["radi_jugador"]
            p.pos.y = GameManager.pilota.pos.y
            p.stop()

            #TODO MOURE JUGADOR
        # fores amunt
        if GameManager.pilota.pos.y > GameManager.params["equips"]["equip1"]["ataca_a_porteria"]:
            p = GameManager.get_furthest_player()
            p.stop()
            GameManager.pilota.stop()
            
            if GameManager.pilota.ultim_toc in GameManager.enemics:

                if GameManager.pilota.pos.x < GameManager.params["camp"]["amplada"]/2:
                    print("corner esquerra amunt")
                    GameManager.pilota.pos.x = 0
                    GameManager.pilota.pos.y = GameManager.params["camp"]["alçada"]
                else:
                    print("corner dreta amunt")
                    GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]
                    GameManager.pilota.pos.y = GameManager.params["camp"]["alçada"] 
            else:
                print("fora amunt")
                GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]/2
                GameManager.pilota.pos.y = GameManager.params["camp"]["alçada"]-GameManager.params["camp"]["area_gran"]["alçada"]
        elif GameManager.pilota.pos.y < GameManager.params["equips"]["equip2"]["ataca_a_porteria"]:
            p = GameManager.get_furthest_player()
            p.stop()
            GameManager.pilota.stop()

            if GameManager.pilota.ultim_toc in GameManager.jugadors:
                if GameManager.pilota.pos.x < GameManager.params["camp"]["amplada"]/2:
                    print("corner esquerra avall")
                    GameManager.pilota.pos.x = 0
                    GameManager.pilota.pos.y = 0
                else:
                    print("corner dreta avall")
                    GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]
                    GameManager.pilota.pos.y = 0 
            else:
                print("fora avall") 
                GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]/2
                GameManager.pilota.pos.y = GameManager.params["camp"]["area_gran"]["alçada"]
                
    @staticmethod
    def run_inputs(IM, wv, deltaTime):
            
        # INPUT
        if keyboard.is_pressed("d"):
            wv.translateWindow(20*deltaTime,0)
        if keyboard.is_pressed("a"):
            wv.translateWindow(-20*deltaTime,0)
        if keyboard.is_pressed("w"):
            wv.translateWindow(0,20*deltaTime)
        if keyboard.is_pressed("s"):
            wv.translateWindow(0,-20*deltaTime)

        # for testing
        
        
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

    @staticmethod
    def test_features(IM, deltaTime):
        if IM.keyDown("t"):
            for i in GameManager.entitats():
                i.vx = (random()-.5)*150
                i.vy = (random()-.5)*150
        
        if keyboard.is_pressed("i"):
            GameManager.pilota.pos.y += 25*deltaTime
        if keyboard.is_pressed("j"):
            GameManager.pilota.pos.x -= 25*deltaTime
        if keyboard.is_pressed("k"):
            GameManager.pilota.pos.y -= 25*deltaTime
        if keyboard.is_pressed("l"):
            GameManager.pilota.pos.x += 25*deltaTime

    @staticmethod
    def get_furthest_player():
        
        # prenem el jugador més llunyà a la pilota
        designated_player = None
        l = []
        if GameManager.pilota.ultim_toc in GameManager.jugadors:
            l = GameManager.enemics
        else:
            l = GameManager.jugadors

        designated_player = l[0]
        for i in l:
            if i.distance(GameManager.pilota) > designated_player.distance(GameManager.pilota):
                designated_player = i
        return designated_player