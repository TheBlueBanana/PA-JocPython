import keyboard
from entitats import *
from camp import *
from inputManager import *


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

    def __init__(self, params):
        GameManager.params = params

        # [Jugador(params["camp"]["amplada"]/2, params["camp"]["alçada"]/6, params["equips"]["radi_jugador"], color=params["equips"]["equip1"]["color"])]
        GameManager.jugadors =  [Jugador(10, 10, 2, vx=10, vy=20),Jugador(0, 10, 1, vx=5, vy=-20), Jugador(30, 20, 3, vx=-10, vy=20), Jugador(80, 20, 3, vx=-10, vy=20),  Jugador(30, 50, 2, vx=-10, vy=20)]
        GameManager.enemics = [Jugador(20, 80, 2, vx=10, vy=-20)]

        GameManager.camp = Camp(params["camp"])
        # Jugador.direction_w_speed = params["direction_w_speed"]
        # Jugador.max_power = params["max_power"]
        # Jugador.min_power = params["min_power"]
    
        GameManager.pilota = Entitat(GameManager.camp.params["amplada"]/2, GameManager.camp.params["alçada"]/2, params["radi_pilota"], color="lightblue")

        return;    
 