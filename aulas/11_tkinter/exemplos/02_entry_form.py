"""
02_entry_form.py

Entrada de texto (Entry) para receber um nome e mostrar saudação.
Executar: python 02_entry_form.py
"""

import tkinter as tk
from tkinter import ttk

def main():
    root = tk.Tk()
    root.title("02 - Entry Form")
    root.geometry("380x160")

    ttk.Label(root, text="Digite seu nome:").pack(anchor='w', padx=12, pady=(12,4))
    entry = ttk.Entry(root, width=30)
    entry.pack(padx=12)

    lbl_result = ttk.Label(root, text="", font=("Arial", 11))
    lbl_result.pack(pady=10)

    def saudar():
        nome = entry.get().strip()
        if nome:
            lbl_result.config(text=f"Bem-vindo(a), {nome}!")
        else:
            lbl_result.config(text="Por favor, digite um nome.")

    ttk.Button(root, text="Saudar", command=saudar).pack(pady=6)

    root.mainloop()

if __name__ == '__main__':
    main()
