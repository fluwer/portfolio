"""Конвертирует исходные скриншоты в WebP, делает миниатюры и пишет manifest.json.

Запуск из корня проекта:
    poetry run python scripts/optimize_images.py [--src DIR]

Исходники берутся из --src (по умолчанию assets/images/_src/<slug>/*),
результат кладётся в assets/images/projects/<slug>/NN.webp и NN_thumb.webp.
manifest.json хранит размеры полноразмерных картинок — их требует лайтбокс.
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / 'assets' / 'images'
OUT = IMAGES / 'projects'
MANIFEST = IMAGES / 'manifest.json'

FULL_MAX = 1920
THUMB_MAX = 720
FULL_QUALITY = 82
THUMB_QUALITY = 75
# Квадрат вокруг лица на исходном портрете 720x1280: (left, top, right, bottom)
AVATAR_BOX = (55, 220, 655, 820)


def _save(img: Image.Image, path: Path, max_side: int, quality: int) -> tuple[int, int]:
    img = img.copy()
    img.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, 'WEBP', quality=quality, method=6)
    return img.size


def _open(path: Path) -> Image.Image:
    img = ImageOps.exif_transpose(Image.open(path))
    return img.convert('RGB')


def build(src: Path) -> dict[str, list[int]]:
    manifest: dict[str, list[int]] = {}
    for project_dir in sorted(p for p in src.iterdir() if p.is_dir()):
        files = sorted(f for f in project_dir.iterdir() if f.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'})
        for index, file in enumerate(files, start=1):
            img = _open(file)
            name = f'{index:02d}'
            full = OUT / project_dir.name / f'{name}.webp'
            size = _save(img, full, FULL_MAX, FULL_QUALITY)
            _save(img, OUT / project_dir.name / f'{name}_thumb.webp', THUMB_MAX, THUMB_QUALITY)
            manifest[full.relative_to(ROOT).as_posix()] = list(size)
            print(f'{file.relative_to(src)} -> {full.relative_to(ROOT)} {size}')
    return manifest


def build_avatar(src: Path) -> None:
    avatar = src / 'avatar.jpg'
    if not avatar.exists():
        return
    img = _open(avatar).crop(AVATAR_BOX)
    _save(img, IMAGES / 'avatar.webp', 800, 85)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--src', type=Path, default=IMAGES / '_src')
    args = parser.parse_args()

    manifest = build(args.src)
    build_avatar(args.src)
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'manifest: {len(manifest)} images')


if __name__ == '__main__':
    main()
