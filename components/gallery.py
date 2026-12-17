import json
from html import escape

from nicegui import ui

from utils.images import size, thumb


def gallery(images: list[str], title: str):
    """Галерея: главное фото, лента миниатюр и полноэкранный просмотр (логика — assets/js/app.js)."""
    items = [{'src': src, 'width': size(src)[0], 'height': size(src)[1], 'alt': f'{title}, фото {i}'}
             for i, src in enumerate(images, start=1)]
    thumbs = ''.join(
        f'<button type="button" class="gallery__thumb{" is-active" if i == 0 else ""}" data-gallery-thumb="{i}" '
        f'aria-label="Фото {i + 1}"><img src="{thumb(src)}" alt="" loading="lazy"></button>'
        for i, src in enumerate(images)
    )
    single = ' gallery--single' if len(images) == 1 else ''
    ui.html(f'''
        <div class="gallery{single}" data-gallery="{escape(json.dumps(items, ensure_ascii=False))}" data-index="0">
          <div class="gallery__stage">
            <img class="gallery__main" src="{images[0]}" alt="{escape(items[0]['alt'])}" draggable="false">
            <span class="gallery__counter">1 / {len(images)}</span>
            <button type="button" class="gallery__btn gallery__btn--zoom" data-gallery-open aria-label="На весь экран">
              <span class="material-icons">open_in_full</span></button>
            <button type="button" class="gallery__btn gallery__btn--prev" data-gallery-prev aria-label="Предыдущее фото">
              <span class="material-icons">chevron_left</span></button>
            <button type="button" class="gallery__btn gallery__btn--next" data-gallery-next aria-label="Следующее фото">
              <span class="material-icons">chevron_right</span></button>
          </div>
          <div class="gallery__thumbs">{thumbs}</div>
        </div>
    ''').classes('min-w-0')
