"""
06_dialogs.py

Demonstração de messagebox: info, warning, error e pergunta (askyesno).
Executar: python 06_dialogs.py
"""

import tkinter as tk
from tkinter import messagebox as mb
from tkinter import ttk

def main():
    root = tk.Tk()
    root.title("06 - Dialogs")
    root.geometry("320x200")

    ttk.Button(root, text="Info", command=lambda: mb.showinfo("Info", "Operação concluída.")).pack(fill='x', padx=12, pady=6)
    ttk.Button(root, text="Aviso", command=lambda: mb.showwarning("Aviso", "Atenção necessária.")).pack(fill='x', padx=12, pady=6)
    ttk.Button(root, text="Erro", command=lambda: mb.showerror("Erro", "Ocorreu um erro.")).pack(fill='x', padx=12, pady=6)

    def confirmar():
        if mb.askyesno("Confirmação", "Deseja realmente sair?"):
            root.destroy()

    ttk.Button(root, text="Sair (confirmar)", command=confirmar).pack(fill='x', padx=12, pady=6)

    root.mainloop()

if __name__ == '__main__':
    main()
