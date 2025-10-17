"""
00_hello_tk.py

Janela simples com um Label.
Executar: python 00_hello_tk.py
"""

import tkinter as tk

def main():
    # Cria a janela principal
    root = tk.Tk()
    root.title("00 - Olá! Bom dia ☀☀☀☀☀☀☀")
    root.geometry("320x120")

    # Label central
    lbl = tk.Label(root, text="Olá! Bom dia ☀☀☀☀☀☀☀", font=("Arial", 14))
    lbl.pack(expand=True, pady=20)

    root.mainloop()

if __name__ == '__main__':
    main()
