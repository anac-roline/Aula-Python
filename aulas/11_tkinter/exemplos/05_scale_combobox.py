"""
05_scale_combobox.py

Exemplo com Scale (slider) e Combobox (lista suspensa).
Executar: python 05_scale_combobox.py
"""

import tkinter as tk
from tkinter import ttk

def main():
    root = tk.Tk()
    root.title("05 - Scale e Combobox")
    root.geometry("380x200")

    ttk.Label(root, text="Volume:").pack(anchor='w', padx=10, pady=(10,0))
    vol = tk.DoubleVar(value=50)
    ttk.Scale(root, from_=0, to=100, orient='horizontal', variable=vol).pack(fill='x', padx=12, pady=6)

    ttk.Label(root, text="Mês:").pack(anchor='w', padx=10, pady=(8,0))
    mes = tk.StringVar()
    combo = ttk.Combobox(root, textvariable=mes, values=["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"], width=12)
    combo.pack(padx=12, pady=6)
    combo.current(0)

    def mostrar():
        print('Volume:', vol.get())
        print('Mês:', mes.get())

    ttk.Button(root, text="Mostrar", command=mostrar).pack(pady=8)

    root.mainloop()

if __name__ == '__main__':
    main()
