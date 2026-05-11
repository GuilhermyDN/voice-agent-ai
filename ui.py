import tkinter as tk
from listener import iniciar_escuta

def iniciar_ui(user):
    root = tk.Tk()
    root.title(f"Olá, {user['nome']}!")

    label = tk.Label(root, text="Clique para começar a escutar sua reunião...")
    label.pack(pady=10)

    def start():
        iniciar_escuta(user)

    botao = tk.Button(root, text="🎙️ START", command=start)
    botao.pack(pady=20)

    root.mainloop()
