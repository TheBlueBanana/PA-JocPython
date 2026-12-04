import tkinter as tk
import time

# CONSTANTS

fps = 1/60
W_PANTALLA = 700
H_PANTALLA = 600



tkobj=tk.Tk() # tk object
w=tk.Canvas(tkobj, width=W_PANTALLA, height=H_PANTALLA) # window
w.pack() # per que computi la finestra com volem

def key_handler(event):
    print(event.char, event.keysym, event.keycode)

tkobj.bind("<Key>", key_handler)

tkobj.mainloop()
print("hola")
while True:
    time.sleep(2)
    print("yeah")