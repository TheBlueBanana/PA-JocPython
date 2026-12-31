import keyboard
from entitats import *
from camp import *
from inputManager import *
from animator import *

from math import ceil, floor, asin, atan

from random import random


class GameManager:
    params = None
    fps = 1/60

    camp = None;
    pilota = None;
    
    jugadors =  []
    enemics = []
    entitats = lambda: [GameManager.pilota] + GameManager.jugadors + GameManager.enemics;

    selected_player = 0
    player_turn = 0 # 0 player 1 machine
    play_state = 0 
    # 0: wait
    # 1: select player
    # 2: set direction
    # 3: set power

    score_jugadors = 0
    score_enemics = 0
    
    pilota_tocada = False

    torn_contrari_delay = 0
    enemic_designated_player = None

    animation = None

    def __init__(self, params):
        GameManager.params = params

        GameManager.camp = Camp(params["camp"])

        GameManager.animation = Animacio("Comença!", params["W_PANTALLA"], params["H_PANTALLA"], params["text_anim_speed"])
        
        GameManager.initializePlayers()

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
            if (j.pos.x + (GameManager.params["stadium_buffer"]-1)*j.r < 0 and j.vx<0) or (j.pos.x > GameManager.camp.params["amplada"] + (GameManager.params["stadium_buffer"]-1)*j.r and j.vx>0):
                    j.vx *= -1
            if (j.pos.y + (GameManager.params["stadium_buffer"]-1)*j.r < 0 and j.vy<0) or (j.pos.y > GameManager.camp.params["alçada"] + (GameManager.params["stadium_buffer"]-1)*j.r and j.vy>0):
                    j.vy *= -1
    
        if (maxv < GameManager.params["stop_speed"]) and GameManager.play_state==0:
            # GameManager.pilota.tocada_torn = False
            GameManager.pilota.ultim_toc = None
            GameManager.play_state=1
            if GameManager.player_turn == 0:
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
                GameManager.animation.reset("Gol!")
            elif GameManager.pilota.pos.y < GameManager.params["equips"]["equip2"]["ataca_a_porteria"]:
                GameManager.score_enemics += 1
                GameManager.initializePlayers()

                print("GOOL")
                GameManager.animation.reset("Gol!")

        # fora lateral
        if GameManager.pilota.pos.x < 0:
            # print("fora esquerra")
            GameManager.animation.reset("Fora!")
            
            GameManager.pilota.pos.x = 0 
            
            p = GameManager.get_nearest_player()
            p.pos.x = -GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
            p.pos.y = GameManager.pilota.pos.y
            GameManager.fora_reset(p)
            
        elif GameManager.pilota.pos.x > GameManager.params["camp"]["amplada"]:
            # print("fora dret")
            GameManager.animation.reset("Fora!")

            GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"] 

            p = GameManager.get_nearest_player()
            p.pos.x = GameManager.params["camp"]["amplada"] + GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
            p.pos.y = GameManager.pilota.pos.y
            GameManager.fora_reset(p)
 
        # fores amunt
        if GameManager.pilota.pos.y > GameManager.params["equips"]["equip1"]["ataca_a_porteria"]:
            
            if GameManager.pilota.ultim_toc in GameManager.enemics:
                GameManager.animation.reset("Corner!")

                p = GameManager.get_nearest_player()            
                GameManager.fora_reset(p)


                if GameManager.pilota.pos.x < GameManager.params["camp"]["amplada"]/2:
                    # print("corner esquerra amunt")
                    GameManager.pilota.pos.x = 0
                    GameManager.pilota.pos.y = GameManager.params["camp"]["alçada"]

                    p.pos.x = GameManager.pilota.pos.x - GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
                else:
                    # print("corner dreta amunt")
                    GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]
                    GameManager.pilota.pos.y = GameManager.params["camp"]["alçada"] 
                    
                    p.pos.x = GameManager.pilota.pos.x + GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
                p.pos.y = GameManager.pilota.pos.y + GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
            
            else:
                GameManager.animation.reset("Fora!")
                # print("fora amunt")

                p = GameManager.get_nearest_player()    
                GameManager.fora_reset(p)
                GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]/2
                GameManager.pilota.pos.y = GameManager.params["camp"]["alçada"]-GameManager.params["camp"]["area_gran"]["alçada"]

                p.pos.x = GameManager.params["camp"]["amplada"]/2
                p.pos.y = GameManager.params["camp"]["alçada"]

                for i in GameManager.jugadors:
                    i.pos.y = min(i.pos.y, GameManager.params["camp"]["alçada"]-GameManager.params["camp"]["area_gran"]["alçada"] - i.r)
        
        elif GameManager.pilota.pos.y < GameManager.params["equips"]["equip2"]["ataca_a_porteria"]:

            if GameManager.pilota.ultim_toc in GameManager.jugadors:
                GameManager.animation.reset("Corner!")

                p = GameManager.get_nearest_player()
                GameManager.fora_reset(p) 
                if GameManager.pilota.pos.x < GameManager.params["camp"]["amplada"]/2:
                    # print("corner esquerra avall")
                    GameManager.pilota.pos.x = 0
                    GameManager.pilota.pos.y = 0

                    p.pos.x = GameManager.pilota.pos.x - GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
                else:
                    # print("corner dreta avall")
                    GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]
                    GameManager.pilota.pos.y = 0 

                    p.pos.x = GameManager.pilota.pos.x + GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
                p.pos.y = GameManager.pilota.pos.y - GameManager.params["fora_dist"]*GameManager.params["equips"]["radi_jugador"]
                
            else:
                GameManager.animation.reset("Fora!")
                # print("fora avall") 

                p = GameManager.get_nearest_player()    
                GameManager.fora_reset(p)
                GameManager.pilota.pos.x = GameManager.params["camp"]["amplada"]/2
                GameManager.pilota.pos.y = GameManager.params["camp"]["area_gran"]["alçada"]
                p.pos.x = GameManager.params["camp"]["amplada"]/2
                p.pos.y = 0
                
                for i in GameManager.enemics:
                    i.pos.y = max(i.pos.y, GameManager.params["camp"]["area_gran"]["alçada"] + i.r)

    @staticmethod
    def falta(afectat):
        GameManager.animation.reset("Falta!")
        
        for i in GameManager.entitats(): 
            if i == afectat or i == GameManager.pilota:
                continue;
            if afectat.distance(i) < Jugador.falta_dist_jug*afectat.r:
                i.move_away_from(afectat, Jugador.falta_dist_jug*afectat.r)

        dx = GameManager.params["camp"]["amplada"]/2 - afectat.pos.x
        dy = GameManager.params["equips"]["equip1" if afectat in GameManager.jugadors else "equip2"]["ataca_a_porteria"] - afectat.pos.y

        module = sqrt(dx**2 + dy**2)
        
        GameManager.pilota.pos.x = afectat.pos.x + dx*Jugador.falta_dist_pilota*afectat.r/module
        GameManager.pilota.pos.y = afectat.pos.y + dy*Jugador.falta_dist_pilota*afectat.r/module

        GameManager.fora_reset(afectat)

    @staticmethod
    def fora_reset(designated_player):
        for i in GameManager.entitats():
            i.stop()
        
        GameManager.player_turn = 0 if designated_player in GameManager.jugadors else 1
        if designated_player in GameManager.enemics:
            GameManager.enemic_designated_player = designated_player
        else:
            GameManager.jugadors[GameManager.selected_player].selected = False
            GameManager.selected_player = GameManager.jugadors.index(designated_player)
            designated_player.selected = True
                
    @staticmethod
    def run_inputs(IM, wv, deltaTime):
            
        # INPUT
        if keyboard.is_pressed("d"):
            wv.translateWindow(GameManager.params["cam_speed"]*deltaTime,0)
        if keyboard.is_pressed("a"):
            wv.translateWindow(-GameManager.params["cam_speed"]*deltaTime,0)
        if keyboard.is_pressed("w"):
            wv.translateWindow(0,GameManager.params["cam_speed"]*deltaTime)
        if keyboard.is_pressed("s"):
            wv.translateWindow(0,-GameManager.params["cam_speed"]*deltaTime)

        # RESET
        if IM.keyDown("r"):
            GameManager.initializePlayers()
            GameManager.score_enemics = 0
            GameManager.score_jugadors = 0
            GameManager.animation.reset("Comença!")

        
        if GameManager.params["test_features_on"]:
            GameManager.test_features(IM, deltaTime)
        
        # Si és el torn de la màquina passem
        if  GameManager.player_turn == 1:
            return;
        
        if IM.keyDown("space"):
            if GameManager.play_state == 1:
                print('select direction')
                GameManager.play_state = 2
                GameManager.jugadors[GameManager.selected_player].selected = 2

            elif GameManager.play_state == 2:
                print('select power')
                Jugador.direction = time.time()
                GameManager.play_state = 3
                GameManager.jugadors[GameManager.selected_player].selected = 3

            elif GameManager.play_state == 3:
                print('Launched!')
                Jugador.power = time.time()

                GameManager.play_state = 0
                GameManager.player_turn = 1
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
            GameManager.pilota.stop()
            GameManager.pilota.pos.y += 25*deltaTime
        if keyboard.is_pressed("j"):
            GameManager.pilota.stop()
            GameManager.pilota.pos.x -= 25*deltaTime
        if keyboard.is_pressed("k"):
            GameManager.pilota.stop()
            GameManager.pilota.pos.y -= 25*deltaTime
        if keyboard.is_pressed("l"):
            GameManager.pilota.stop()
            GameManager.pilota.pos.x += 25*deltaTime

    @staticmethod
    def get_nearest_player():
        
        # prenem el jugador més llunyà a la pilota
        designated_player = None
        l = []
        if GameManager.pilota.ultim_toc in GameManager.jugadors:
            l = GameManager.enemics
        else:
            l = GameManager.jugadors

        designated_player = l[0]
        for i in l:
            if i.distance(GameManager.pilota) < designated_player.distance(GameManager.pilota):
                designated_player = i
        
        return designated_player

    @staticmethod
    def tir_maquina(deltaTime):
        if GameManager.torn_contrari_delay== 0:
            if GameManager.enemic_designated_player is None:
                GameManager.designate_enemic()

            GameManager.enemic_designated_player.selected = True
            dx = GameManager.pilota.pos.x - GameManager.enemic_designated_player.pos.x
            dy = GameManager.pilota.pos.y - GameManager.enemic_designated_player.pos.y

            if (dx != 0):
                theta = atan(dy/dx) + (0 if dx>0 else pi) 
            else:
                theta = pi/2 if dy >0 else -pi/2
            Jugador.direction = (theta + random()*GameManager.params["enemy_dir_error"])/Jugador.direction_w_speed
            pw = GameManager.enemic_designated_player.distance(GameManager.pilota)/GameManager.camp.params["amplada"] + (random()-0.5)*GameManager.params["enemy_rand_power"]
            pw = min(1, max(-1, pw))
            # print(f'power = {pw}')
            Jugador.power = asin(pw) / Jugador.power_w_speed
            GameManager.enemic_designated_player.selected = 3

        GameManager.torn_contrari_delay += deltaTime
        
        if GameManager.torn_contrari_delay > GameManager.params["torn_maquina_delay"]:
            GameManager.enemic_designated_player.launch()
            GameManager.enemic_designated_player = None
            GameManager.torn_contrari_delay = 0
            GameManager.play_state = 0
            GameManager.player_turn = 0

    @staticmethod
    def designate_enemic():
        GameManager.enemic_designated_player = GameManager.enemics[floor(random()*len(GameManager.enemics))] 
        for i in GameManager.enemics:
            if random() < GameManager.params["enemy_rand_select"] or (random()<GameManager.params["enemy_rand_select"] and (GameManager.pilota.pos.y - GameManager.enemic_designated_player.pos.y) > 0):
                continue;
            if GameManager.enemic_designated_player.distance(GameManager.pilota) > i.distance(GameManager.pilota):
                GameManager.enemic_designated_player = i

    @staticmethod
    def repinta(w, wv, deltaTime):
        w.delete("all")
        
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] - Camp.params["amplada"]*10, Camp.params["punt_inicial"]["y"] - Camp.params["alçada"]*10))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + Camp.params["amplada"]*10, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]*10))        
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y, fill="white")

        GameManager.camp.pinta(w, wv)
    
        for j in GameManager.entitats():
            j.pinta(w, wv, deltaTime);
    
        # w.create_text(100, 20, text=f'fps:{round(1/(max(GameManager.fps, deltaTime)), 2)}', width="2c")
        GameManager.animation.pinta(w, deltaTime)
    
        w.create_text(GameManager.params["W_PANTALLA"]/2, 30, text = f'{GameManager.score_jugadors} - {GameManager.score_enemics}', font=ft.Font(family='Helvetica',
            size=20, weight='bold'))
        
    
        w.update()