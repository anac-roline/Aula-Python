"""
04_text_message.py

Uso dos widgets Text e Message para exibir e editar texto mais longo.
Executar: python 04_text_message.py
"""

import tkinter as tk
from tkinter import ttk

def main():
    root = tk.Tk()
    root.title("04 - Text e Message")
    root.geometry("480x260")

    ttk.Label(root, text="Área de texto:").pack(anchor='w', padx=10, pady=(10,0))
    txt = tk.Text(root, height=6, width=54)
    txt.pack(padx=10, pady=6)
    txt.insert(tk.END, "Escreva aqui um texto livre.\nEx.: Observações do usuário...")

    msg = tk.Message(root, text="Mensagem curta de informação para o usuário. Use Message para textos de aviso.", width=400)
    msg.pack(padx=10, pady=6)

    root.mainloop()

if __name__ == '__main__':
    main()
