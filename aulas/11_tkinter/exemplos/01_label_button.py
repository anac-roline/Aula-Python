"""
01_label_button.py

Exemplo de Label e Button: o botão altera o texto do label.
Executar: python 01_label_button.py
"""

import tkinter as tk

def main():
    root = tk.Tk()
    root.title("01 - Label e Button")
    root.geometry("360x140")
    root.configure(background="yellow")

    lbl = tk.Label(root, background="pink", text=" Confirmar", font=("Arial", 12))
    lbl.pack(pady=10)

    def on_click():
        # Altera o texto do label quando o botão é clicado
        lbl.config(text="Salvo!")

    btn = tk.Button(root, background="pink", text="Clique", command=on_click)
    btn.pack(pady=8)

    root.mainloop()

if __name__ == '__main__':
    main()
