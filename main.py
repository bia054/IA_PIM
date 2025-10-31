import tkinter as tk
from interface_ia import iniciar_ia

janela = tk.Tk()
janela.title("sistema academico com ia")
janela.geometry("400x500")

frame_principal = tk.Frame(janela)
frame_principal.pack(fill="both", expand=True)

iniciar_ia(frame_principal)

janela.mainloop()