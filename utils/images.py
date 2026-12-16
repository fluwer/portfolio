import json
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / 'assets' / 'images' / 'manifest.json'


@cache
def _manifest() -> dict[str, list[int]]:
    return json.loads(MANIFEST.read_text(encoding='utf-8'))


def project_images(slug: str) -> list[str]:
    """URL всех картинок проекта в порядке номеров."""
    prefix = f'assets/images/projects/{slug}/'
    images = sorted(f'/{path}' for path in _manifest() if path.startswith(prefix))
    if not images:
        raise ValueError(f'Нет картинок для проекта "{slug}" — запустите scripts/optimize_images.py')
    return images


def thumb(src: str) -> str:
    return src.removesuffix('.webp') + '_thumb.webp'


def size(src: str) -> tuple[int, int]:
    width, height = _manifest()[src.lstrip('/')]
    return width, height
