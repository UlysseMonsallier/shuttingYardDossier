import tkinter as tk
import shunting_yard as sy
fenetre = tk.Tk()
fenetre.title("Shunting_Yard")


tk.Label(fenetre, text="Expression :").pack()

zone_texte = tk.Entry(fenetre, width=30)
zone_texte.pack()
bouton = tk.Button(fenetre, text="Infix to postfix", command=lambda: sy.tokenize(zone_texte, fenetre))
bouton.pack()

fenetre.mainloop()
