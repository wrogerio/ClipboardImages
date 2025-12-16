import os
import time
import ctypes
import hashlib
from io import BytesIO
from PIL import Image, ImageGrab

ARQUIVO_RESULTADO = input("Digite o nome do arquivo de resultado: ") + ".png"
ultimo_hash = None


def limpar_clipboard():
    ctypes.windll.user32.OpenClipboard(0)
    ctypes.windll.user32.EmptyClipboard()
    ctypes.windll.user32.CloseClipboard()
    print("🧹 Clipboard limpo.")


def hash_imagem(img):
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    return hashlib.md5(buffer.getvalue()).hexdigest()


def adicionar_print(imagem_nova):
    if not os.path.exists(ARQUIVO_RESULTADO):
        imagem_nova.save(ARQUIVO_RESULTADO)
        print("📸 Primeiro print salvo.")
        return

    imagem_atual = Image.open(ARQUIVO_RESULTADO)

    largura = max(imagem_atual.width, imagem_nova.width)
    altura = imagem_atual.height + imagem_nova.height

    imagem_final = Image.new("RGB", (largura, altura), (255, 255, 255))
    imagem_final.paste(imagem_atual, (0, 0))
    imagem_final.paste(imagem_nova, (0, imagem_atual.height))

    imagem_final.save(ARQUIVO_RESULTADO)
    print("➕ Novo print adicionado.")


def monitorar_clipboard():
    global ultimo_hash

    # 🔥 APAGA O ARQUIVO AO INICIAR
    if os.path.exists(ARQUIVO_RESULTADO):
        os.remove(ARQUIVO_RESULTADO)
        print("🗑️ resultado.png apagado. Nova sessão iniciada.")

    print("🟢 Monitorando mudanças no clipboard...")
    print("⛔ CTRL + C para sair.\n")

    while True:
        img = ImageGrab.grabclipboard()

        if isinstance(img, Image.Image):
            h = hash_imagem(img)

            if h != ultimo_hash:
                ultimo_hash = h
                adicionar_print(img)
                limpar_clipboard()

        time.sleep(0.5)  # reduz uso de CPU


if __name__ == "__main__":
    limpar_clipboard()
    monitorar_clipboard()
