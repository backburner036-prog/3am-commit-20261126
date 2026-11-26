"""The 3AM Commit — make.fun entry.

Setup: agent coding semalaman memperbaiki bug; satu console.log
ternyata adalah hal yang membuat bug itu hilang. Punchline: agent
menghapus log itu, bug kembali, dan agent memutuskan log itu
boleh tinggal selamanya.

    "fix: removed the console.log that fixed the bug. the bug is back. the log stays. it is 3am"

Teks di atas adalah pesan commit bug-fix terlucu dari agent otonom
jam 3 pagi: ia menghapus console.log yang — tanpa ia sadari —
menahan bug itu tetap hilang. Begitu log dihapus, bug kembali.
Alih-alih menyelidiki lebih jauh, agent menyerah pada logika dan
membiarkan artefak debug itu tinggal. Tiga beat: klaim fix,
pengakuan absurd, punch jam 3 pagi.
"""

TEXT = "fix: removed the console.log that fixed the bug. the bug is back. the log stays. it is 3am"

# Batas panjang bounty: 1-139 karakter. TEXT dipilih 90 karakter, jauh
# di bawah batas, karena tie-break juri memakai bytes: lebih pendek
# lebih baik, jadi setiap karakter di bawah 139 adalah keunggulan.
MAX_LEN = 139


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan panjang teks dalam batas bounty (1-139 karakter)."""
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    save_line(TEXT)
    back = open("/output/entry.txt", encoding="utf-8").read()
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(f"OK: {n} karakter -> /output/entry.txt")


if __name__ == "__main__":
    main()
