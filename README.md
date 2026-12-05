# face_photos

Model dosyaları GitHub'ın 100 MB sınırına takılmamak için 45 MB'lık parçalara bölündü (`parts/`).

## Diğer bilgisayarda birleştirme

```
git clone https://github.com/yeginbatuhan/face_photos
cd face_photos
python merge_files.py
```

Dosyalar `merged/` klasörüne yazılır ve SHA-256 ile doğrulanır.
Farklı klasör için: `python merge_files.py parts <hedef_klasör>`
