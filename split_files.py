"""Bir klasördeki tüm dosyaları GitHub'a uygun parçalara böler.

Kullanım: python split_files.py <kaynak_klasör> <çıktı_klasörü> [parça_MB]
Her dosya <çıktı>/<göreli_yol>.partNNN olarak yazılır ve manifest.json oluşturulur.
"""
import hashlib
import json
import os
import sys

CHUNK_MB = 45  # GitHub 50 MB'ta uyarı, 100 MB'ta red veriyor


def main():
    src, out = sys.argv[1], sys.argv[2]
    chunk = int(sys.argv[3] if len(sys.argv) > 3 else CHUNK_MB) * 1024 * 1024
    manifest = {"chunk_size": chunk, "files": []}
    for root, _, files in os.walk(src):
        for name in sorted(files):
            path = os.path.join(root, name)
            rel = os.path.relpath(path, src).replace(os.sep, "/")
            dest_base = os.path.join(out, rel)
            os.makedirs(os.path.dirname(dest_base) or out, exist_ok=True)
            sha = hashlib.sha256()
            parts = []
            with open(path, "rb") as f:
                i = 0
                while True:
                    data = f.read(chunk)
                    if not data and i > 0:
                        break
                    sha.update(data)
                    part_name = f"{rel}.part{i:03d}"
                    with open(os.path.join(out, part_name), "wb") as p:
                        p.write(data)
                    parts.append(part_name)
                    i += 1
                    if len(data) < chunk:
                        break
            manifest["files"].append({
                "path": rel,
                "size": os.path.getsize(path),
                "sha256": sha.hexdigest(),
                "parts": parts,
            })
            print(f"{rel}: {len(parts)} parça")
    with open(os.path.join(out, "manifest.json"), "w", encoding="utf-8") as m:
        json.dump(manifest, m, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
