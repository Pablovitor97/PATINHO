import tkinter as tk
import time
import datetime
import pyttsx3
import os
import platform
from PIL import Image, ImageTk

# Configura TTS (fala)
engine = pyttsx3.init()

def falar_texto(texto):
    engine.say(texto)
    engine.runAndWait()

def abrir_calendario():
    sistema = platform.system()
    if sistema == "Windows":
        os.system("start outlookcal:")  # abre calendário do Windows (Outlook)
    elif sistema == "Darwin":  # macOS
        os.system("open -a Calendar")
    elif sistema == "Linux":
        os.system("gnome-calendar &")
    else:
        print("Sistema não suportado para abrir calendário.")

# Função principal: patinho animado
def patinho_andar():
    root = tk.Tk()
    root.title("Patinho Andando")
    root.geometry("900x300")

    canvas = tk.Canvas(root, width=900, height=300, bg="skyblue")
    canvas.pack()

    # Carregar imagem do pato
    try:
        img = Image.open("patinho.png")  # coloque uma imagem 'patinho.png' na mesma pasta
        img = img.resize((80, 80))  # redimensiona
        pato_img = ImageTk.PhotoImage(img)
    except Exception as e:
        print("Erro ao carregar imagem do pato:", e)
        return

    pato = canvas.create_image(50, 200, image=pato_img, anchor=tk.CENTER)

    def animar():
        # Andando para a direita
        for x in range(0, 750, 10):
            canvas.move(pato, 10, 0)
            root.update()
            time.sleep(0.05)

        # Abre calendário
        abrir_calendario()

        # Fala data/hora
        agora = datetime.datetime.now()
        texto_data = f"Hoje é {agora.day} de {agora.strftime('%B')} de {agora.year}, {agora.hour} horas e {agora.minute} minutos."
        falar_texto(texto_data)

        # Andando para a esquerda
        for x in range(0, 750, 10):
            canvas.move(pato, -10, 0)
            root.update()
            time.sleep(0.05)

        root.after(3000, animar)  # repete a cada 3 segundos

    root.after(1000, animar)
    root.mainloop()

if __name__ == "__main__":
    patinho_andar()
