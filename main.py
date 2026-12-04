#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Kompetisi: u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6
Menulis satu cerita pendek Bahasa Indonesia (maksimal 1000 karakter) ke
$MAKEFUN_OUTPUT (default /output/entry.txt). Deterministik, tanpa network.
"""

import os

STORY = """Di sudut Pasar Senja, Pak Darman menambal payung. Sembilan tahun tak ada hujan di kota itu, tapi payung-payung tetap datang: gagangnya patah, kainnya robek, rusuknya bengkok. Pemiliknya tak pernah menawar — mereka hanya ingin payung itu terbuka lagi.

Setiap sore, Darman membuka satu payung yang sudah diperbaiki, menengadah ke langit kosong, lalu menutupnya pelan-pelan, seperti menutup surat tak terkirim.

Suatu malam, seorang anak membawa payung merah kecil bergagang patah. "Punya Ibu," katanya. "Katanya, payung ini dibuka saat hujan turun."

Darman menambalnya dengan kawat terakhir di laci.

Esok pagi, langit mendung. Anak itu membuka payung merah di tengah pasar — dan hujan turun, pertama kali setelah sembilan tahun. Satu demi satu, orang-orang membuka payung simpanan mereka. Di atas Pasar Senja, ratusan payung mekar seperti bunga. Di sudut kiosnya, Darman membuka payungnya sendiri — yang sembilan tahun ia biarkan rusak, karena tak ada hujan yang perlu dibuktikan."""


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
