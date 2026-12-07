"""One Perfect Dish: Rendang Daging Sapi (Padang).

Writes a single concrete Indonesian recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. Deterministic: the same bytes on every run.
"""

import os
import sys

RECIPE = """RENDANG DAGING SAPI - Padang, Sumatera Barat (4 porsi)

Bahan: 500 g daging sapi has dalam, potong 4 cm; 400 ml santan kental; 2 batang serai, memarkan; 3 lembar daun jeruk; 2 lembar daun salam; 1 ruas lengkuas, memarkan; 1 sdt garam; 1 sdt gula merah.

Bumbu halus: 8 cabai merah keriting, 6 bawang merah, 4 bawang putih, 3 cm kunyit, 2 cm jahe, 1 sdt ketumbar sangrai, 1/2 sdt jintan.

Cara: 1. Tumis bumbu halus dengan sedikit minyak sampai harum dan berminyak, sekitar 5 menit. 2. Masukkan serai, daun jeruk, salam, dan lengkuas; aduk 1 menit. 3. Masukkan daging, aduk sampai berubah warna. 4. Tuang santan, garam, dan gula merah. Didihkan, lalu kecilkan api. 5. Masak perlahan 2-2,5 jam, aduk sesekali, sampai santan menyusut dan berminyak, daging empuk berbalut bumbu cokelat kehitaman. 6. Koreksi rasa: gurih, pedas hangat, manis samar.

Sajikan dengan nasi putih hangat. Daging lembut berserat, bumbu pekat berminyak, aromanya bikin lapar - rendang asli makin lama makin meresap.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    # Self-gate: the competition gate requires 1-1000 UTF-8 characters.
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry.txt must be 1-1000 characters, got %d" % len(text))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
