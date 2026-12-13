#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera icone.ico (emoji 🕵️ Detetive, fonte colorida Segoe UI Emoji do Windows) para o
executavel e a janela. Usado apenas no build (requer Pillow)."""
import os

from PIL import Image, ImageDraw, ImageFont

EMOJI = "\U0001F575\uFE0F"   # 🕵️ detetive
FONTE = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "seguiemj.ttf")
TAMANHOS = [16, 24, 32, 48, 64, 128, 256]


def main():
    lado = 1000
    img = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    fonte = ImageFont.truetype(FONTE, 400)
    d = ImageDraw.Draw(img)
    d.text((lado // 2, lado // 2), EMOJI, font=fonte, embedded_color=True, anchor="mm")
    img = img.crop(img.getbbox())
    q = max(img.size)
    quadrado = Image.new("RGBA", (q, q), (0, 0, 0, 0))
    quadrado.paste(img, ((q - img.width) // 2, (q - img.height) // 2))
    aqui = os.path.dirname(os.path.abspath(__file__))
    quadrado.resize((256, 256), Image.LANCZOS).save(os.path.join(aqui, "icone.ico"),
                                                    sizes=[(t, t) for t in TAMANHOS])
    quadrado.resize((64, 64), Image.LANCZOS).save(os.path.join(aqui, "icone.png"))
    print("Gerado icone.ico e icone.png")


if __name__ == "__main__":
    main()
