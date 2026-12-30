from worldview.VPoint import *
from worldview.WorldView import *
from worldview.WPoint import *

import tkinter.font as ft

from math import ceil, sin, pi

class Animacio:
    W_PANTALLA = 100
    H_PANTALLA = 100
    text_anim_speed = 1

    def __init__(self, text, W_PANTALLA, H_PANTALLA, text_anim_speed):
        self.text = text
        self.time = 0
        Animacio.W_PANTALLA = W_PANTALLA
        Animacio.H_PANTALLA = H_PANTALLA
        Animacio.text_anim_speed = text_anim_speed

    def reset(self, text):
        self.time = 0
        self.text = text

    def pinta(self, w, deltaTime):
        if self.text != "":
            w.create_text(Animacio.W_PANTALLA/2, Animacio.H_PANTALLA/7, text =self.text, font = ft.Font(family='Helvetica',
            size=ceil(30*sin(self.time*Animacio.text_anim_speed)), weight='normal'))
            self.time += deltaTime

            if self.time*Animacio.text_anim_speed >= pi:
                self.time = 0
                self.text = ""

