from vali import (
    tee_vali,
    joonista_vali,
    saab_panna,
    lukusta_kuju,
    puhasta_tais_read,
    WIDTH,
)
from kuju import vota_kuju


def mang():
    vali = tee_vali()
    kuju = vota_kuju()

    px = WIDTH // 2 - 1
    py = 0

    while True:
        joonista_vali(vali, px, py, kuju)
        käsk = input("> ").strip().lower()

        if käsk == "q":
            print("Mängija lõpetas mängu.")
            break

        if käsk == "a":
            if saab_panna(vali, px - 1, py, kuju):
                px -= 1
        elif käsk == "d":
            if saab_panna(vali, px + 1, py, kuju):
                px += 1
        elif käsk == "s":
            if saab_panna(vali, px, py + 1, kuju):
                py += 1

        if saab_panna(vali, px, py + 1, kuju):
            py += 1
        else:
            lukusta_kuju(vali, px, py, kuju)
            kustutatud = puhasta_tais_read(vali)

            if kustutatud > 0:
                joonista_vali(vali, px, py, kuju)
                print("Võit! Täitsid vähemalt ühe rea.")
                break

            kuju = vota_kuju()
            px = WIDTH // 2 - 1
            py = 0

            if not saab_panna(vali, px, py, kuju):
                joonista_vali(vali, px, py, kuju)
                print("Mäng läbi: väli on täis, uus kuju ei mahu.")
                break


if __name__ == "__main__":
    mang()

