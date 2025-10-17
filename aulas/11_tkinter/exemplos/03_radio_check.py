"""
03_radio_check.py

Exemplo com Radiobuttons (seleção única) e Checkbuttons (seleção múltipla).
Executar: python 03_radio_check.py
"""

import tkinter as tk
from tkinter import ttk

def main():
    root = tk.Tk()
    root.title("03 - Radio e Check")
    root.geometry("360x220")

    # Radiobuttons
    ttk.Label(root, text="Escolha uma linguagem:").pack(anchor='w', padx=10, pady=(10,0))
    escolha = tk.StringVar(value="Python")
    for lang in ['Python', 'C++', 'JavaScript']:
        ttk.Radiobutton(root, text=lang, variable=escolha, value=lang).pack(anchor='w', padx=20)

    # Checkbuttons
    ttk.Label(root, text="Preferências:").pack(anchor='w', padx=10, pady=(10,0))
    dark = tk.IntVar()
    autosave = tk.IntVar()
    ttk.Checkbutton(root, text="Tema escuro", variable=dark).pack(anchor='w', padx=20)
    ttk.Checkbutton(root, text="Salvar automático", variable=autosave).pack(anchor='w', padx=20)

    def mostrar():
        sel = escolha.get()
        prefs = []
        if dark.get():
            prefs.append('Tema escuro')
        if autosave.get():
            prefs.append('Salvar automático')
        print('Selecionado:', sel)
        print('Preferências:', prefs)

    ttk.Button(root, text="Mostrar no console", command=mostrar).pack(pady=12)

    root.mainloop()

if __name__ == '__main__':
    main()
