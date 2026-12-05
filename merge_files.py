"""Parçaları birleştirip orijinal dosyaları geri oluşturur ve SHA-256 ile doğrular.

Kullanım: python merge_files.py [parça_klasörü] [çıktı_klasörü]
Varsayılan: parça klasörü = ./parts, çıktı = ./merged
"""
import hashlib
import json
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    parts_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "parts")
    out_dir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "merged")
    with open(os.path.join(parts_dir, "manifest.json"), encoding="utf-8") as m:
        manifest = json.load(m)
    ok = True
    for entry in manifest["files"]:
        dest = os.path.join(out_dir, entry["path"])
        os.makedirs(os.path.dirname(dest) or out_dir, exist_ok=True)
        sha = hashlib.sha256()
        with open(dest, "wb") as out:
            for part in entry["parts"]:
                with open(os.path.join(parts_dir, part), "rb") as p:
                    while True:
                        buf = p.read(8 * 1024 * 1024)
                        if not buf:
                            break
                        sha.update(buf)
                        out.write(buf)
        good = sha.hexdigest() == entry["sha256"] and os.path.getsize(dest) == entry["size"]
        ok &= good
        print(f"{'OK  ' if good else 'HATA'} {entry['path']}")
    print("Tüm dosyalar doğrulandı." if ok else "Bazı dosyalar hatalı!")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
