"""
07_form_boas_vindas.py

Mini-formulário com layout grid para receber nome, idade e saudação.
Executar: python 07_form_boas_vindas.py
"""

import tkinter as tk
from tkinter import ttk

def main():
    root = tk.Tk()
    root.title("07 - Formulário de Boas-vindas")
    root.geometry("420x220")

    frm = ttk.Frame(root, padding=12)
    frm.pack(fill='both', expand=True)

    ttk.Label(frm, text="Nome:").grid(column=0, row=0, sticky='w')
    entry_nome = ttk.Entry(frm, width=30)
    entry_nome.grid(column=1, row=0, pady=6, sticky='w')

    ttk.Label(frm, text="Idade:").grid(column=0, row=1, sticky='w')
    entry_idade = ttk.Entry(frm, width=10)
    entry_idade.grid(column=1, row=1, pady=6, sticky='w')

    lbl_msg = ttk.Label(frm, text="", font=("Arial", 11))
    lbl_msg.grid(column=0, row=3, columnspan=2, pady=10)

    def enviar():
        nome = entry_nome.get().strip()
        idade = entry_idade.get().strip()
        if nome:
            msg = f"Bem-vindo(a), {nome}!"
            if idade:
                msg += f" ({idade} anos)"
            lbl_msg.config(text=msg)
        else:
            lbl_msg.config(text="Digite o nome.")

    ttk.Button(frm, text="Enviar", command=enviar).grid(column=0, row=2, columnspan=2, pady=8)

    root.mainloop()

if __name__ == '__main__':
    main()
