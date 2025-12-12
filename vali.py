# vali.py
# Mänguväli: loome välja, joonistame, kontrollime ja puhastame ridu.

import os

WIDTH = 10   # välja laius (veerud)
HEIGHT = 15  # välja kõrgus (read)


def tee_vali():
    """Loome tühja välja (täidetud tühikutega)."""
    return [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]


def puhasta_ekraan():
    """Puhastame konsooli (Windows + muu)."""
    os.system("cls" if os.name == "nt" else "clear")


def joonista_vali(vali, px, py, kuju):
    """
    Joonistame välja ja langeva kuju.
    px, py – kuju vasak ülemine nurk.
    kuju – 0/1 maatriks (meie 2x2 ruut).
    """
    puhasta_ekraan()
    print("Lihtne tekstipõhine Tetris (2x2 ruut)")
    print("Käsud: a=vasak, d=parem, s=alla, q=välju")
    print("+" + "-" * WIDTH + "+")

    for y in range(HEIGHT):
        rida = ""
        for x in range(WIDTH):
            sees = False
            for dy in range(len(kuju)):
                for dx in range(len(kuju[0])):
                    if kuju[dy][dx] == 1:
                        if x == px + dx and y == py + dy:
                            sees = True
            if sees:
                rida += "@"
            else:
                rida += vali[y][x]
        print("|" + rida + "|")
    print("+" + "-" * WIDTH + "+")
    print("Eesmärk: täida vähemalt üks terve rida.")


def saab_panna(vali, px, py, kuju):
    """Kas kuju saab panna asukohta px, py?"""
    for dy in range(len(kuju)):
        for dx in range(len(kuju[0])):
            if kuju[dy][dx] != 1:
                continue
            x = px + dx
            y = py + dy

            # väljaspool välja
            if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
                return False

            # ruut juba täidetud
            if vali[y][x] == "#":
                return False
    return True


def lukusta_kuju(vali, px, py, kuju):
    """Paneme kuju väljale (tühik -> '#')."""
    for dy in range(len(kuju)):
        for dx in range(len(kuju[0])):
            if kuju[dy][dx] != 1:
                continue
            x = px + dx
            y = py + dy
            if 0 <= x < WIDTH and 0 <= y < HEIGHT:
                vali[y][x] = "#"


def puhasta_tais_read(vali):
    """
    Eemaldame kõik read, kus on ainult '#'.
    Tagastame, mitu rida kadus.
    """
    uued_read = []
    kustutatud = 0

    for rida in vali:
        if all(rakk == "#" for rakk in rida):
            kustutatud += 1
        else:
            uued_read.append(rida)

    # lisame tühjad read üles
    while len(uued_read) < HEIGHT:
        uued_read.insert(0, [" " for _ in range(WIDTH)])

    # kirjutame tagasi
    for i in range(HEIGHT):
        vali[i] = uued_read[i]

    return kustutatud
