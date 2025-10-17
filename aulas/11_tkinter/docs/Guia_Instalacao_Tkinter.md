# Guia de Instalação do Tkinter

Linux (Debian/Ubuntu):

```bash
sudo apt-get update
sudo apt-get install -y python3-tk
```

WSL (Windows Subsystem for Linux):

- Instale um X Server no Windows (por exemplo, VcXsrv ou Xming) e configure o DISPLAY antes de executar aplicações gráficas.

Windows / macOS:

- Em geral, o Tkinter já vem incluído na instalação oficial do Python. Verifique com:

```bash
python -c "import tkinter; print(tkinter.TkVersion)"
```

Observações

- Se o import falhar, instale ou atualize o Python pela página oficial ou use o gerenciador de pacotes do seu sistema.
- Em ambientes online (notebooks), janelas nativas podem não ser exibidas; prefira executar localmente.