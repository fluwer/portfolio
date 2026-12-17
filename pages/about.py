import json
from html import escape

from nicegui import ui

from components.section import section, section_head
from data.about import CAPTIONS, HOBBIES, PHOTOS, TEXT
from utils.images import size, thumb


def photo_grid(photos: list[str]):
    """Сетка живых фото; клик открывает полноэкранный просмотр (логика — assets/js/app.js)."""
    items = []
    for i, src in enumerate(photos):
        width, height = size(src)
        items.append({'src': src, 'width': width, 'height': height,
                      'alt': CAPTIONS.get(i, f'Ренат Аюпов, фото {i + 1}')})
    tiles = ''.join(
        f'<button type="button" class="photo-tile" data-photo-index="{i}" aria-label="{escape(item["alt"])}">'
        f'<img src="{thumb(item["src"])}" alt="{escape(item["alt"])}" loading="lazy"></button>'
        for i, item in enumerate(items)
    )
    ui.html(f'<div class="photo-grid" data-photos="{escape(json.dumps(items, ensure_ascii=False))}">'
            f'{tiles}</div>').classes('reveal')


def content():
    with section('about'):
        section_head('Обо мне', 'Вне работы')
        with ui.element('div').classes('about__intro reveal'):
            ui.label(TEXT).classes('lead')
            with ui.element('div').classes('skill-card__chips'):
                for hobby in HOBBIES:
                    ui.label(hobby).classes('chip')
        photo_grid(PHOTOS)
