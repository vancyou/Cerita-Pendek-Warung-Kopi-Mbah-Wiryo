"""Write exactly one short story to /output/entry.txt.

The story is "Warung Kopi Mbah Wiryo": a coffee stall that only appears at dusk
for those who have lost something. At most 1000 characters.
"""
import os


STORY = "Warung kopi Mbah Wiryo hanya muncul saat senja, di tikungan jalan yang berbeda-beda setiap harinya. Tidak ada papan nama, tidak ada harga. Siapa pun yang kehilangan sesuatu — kunci, dompet, atau seseorang — akan menemukan warung itu. Mbah Wiryo hanya akan menyeduh satu cangkir kopi dan berkata, Minum dulu. Yang hilang biasanya pulang kalau tidak dicari dengan marah. Malam itu, seorang perempuan yang kehilangan anaknya sepuluh tahun lalu menyeruput kopinya — dan dari uap yang mengepul, ia melihat anaknya melambai dari seberang jalan, tersenyum, lalu menghilang bersama senja."


def main():
    assert STORY and len(STORY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
