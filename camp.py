from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *

class Camp:
    params = {}
    def __init__(self, params):
        Camp.params = params

    def pinta(self, w, wv):
        # forma
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"], Camp.params["punt_inicial"]["y"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + Camp.params["amplada"], Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        # areas grans

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["area_gran"]["amplada"])/2, Camp.params["punt_inicial"]["y"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["area_gran"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["area_gran"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["area_gran"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["area_gran"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"] - Camp.params["area_gran"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        #petites
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["area_petita"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"] - Camp.params["area_petita"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        #porteries
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"] - Camp.params["porteria"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"] + Camp.params["porteria"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        # cercle
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + Camp.params["amplada"]/2 + Camp.params["radi_centre"], Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]/2 + Camp.params["radi_centre"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + Camp.params["amplada"]/2 - Camp.params["radi_centre"], Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]/2 - Camp.params["radi_centre"]))
        w.create_oval(p1.x, p1.y, p2.x, p2.y)

        # linia central
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"], Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]/2 ))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + Camp.params["amplada"], Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]/2))
        w.create_oval(p1.x, p1.y, p2.x, p2.y)

        # estadi
        from gameManager import GameManager
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] - GameManager.params["equips"]["radi_jugador"]*GameManager.params["stadium_buffer"], Camp.params["punt_inicial"]["y"] - GameManager.params["equips"]["radi_jugador"]*GameManager.params["stadium_buffer"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + Camp.params["amplada"] + GameManager.params["equips"]["radi_jugador"]*GameManager.params["stadium_buffer"], Camp.params["punt_inicial"]["y"] + Camp.params["alçada"] + GameManager.params["equips"]["radi_jugador"]*GameManager.params["stadium_buffer"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y, dash=(3, 2))

