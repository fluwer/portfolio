import PhotoSwipeLightbox from 'https://cdn.jsdelivr.net/npm/photoswipe@5.4.4/dist/photoswipe-lightbox.esm.min.js';

const PSWP_MODULE = 'https://cdn.jsdelivr.net/npm/photoswipe@5.4.4/dist/photoswipe.esm.min.js';

/* ---------- Активный пункт навигации ---------- */
function watchSections() {
    const links = new Map(
        [...document.querySelectorAll('.nav__link')].map(link => [link.getAttribute('href').slice(1), link]),
    );
    const sections = [...links.keys()].map(id => document.getElementById(id)).filter(Boolean);
    if (!sections.length) return false;

    let frame = 0;
    const update = () => {
        frame = 0;
        // Активна последняя секция, верх которой выше 40% экрана; у самого низа — последняя
        const atBottom = innerHeight + scrollY >= document.documentElement.scrollHeight - 4;
        let active = sections[0];
        for (const section of sections) {
            if (section.getBoundingClientRect().top <= innerHeight * 0.4) active = section;
        }
        if (atBottom) active = sections[sections.length - 1];
        links.forEach((link, id) => link.classList.toggle('is-active', id === active.id));
    };
    addEventListener('scroll', () => { frame ||= requestAnimationFrame(update); }, {passive: true});
    update();
    return true;
}

// Разметку рисует NiceGUI после загрузки скрипта — ждём появления секций
if (!watchSections()) {
    const waiter = new MutationObserver(() => watchSections() && waiter.disconnect());
    waiter.observe(document.body, {childList: true, subtree: true});
}

/* ---------- Полноэкранный просмотр ---------- */
let lightboxOpen = false;

function openLightbox(items, index, onChange) {
    const lightbox = new PhotoSwipeLightbox({
        dataSource: items,
        pswpModule: () => import(PSWP_MODULE),
        // внутри диалога Quasar, чтобы не воевать с его ловушкой фокуса
        appendToEl: document.querySelector('.q-dialog') ?? document.body,
        bgOpacity: 0.94,
        showHideAnimationType: 'fade',
        wheelToZoom: true,
        padding: {top: 40, bottom: 40, left: 16, right: 16},
        indexIndicatorSep: ' / ',
        closeTitle: 'Закрыть (Esc)',
        zoomTitle: 'Увеличить',
        arrowPrevTitle: 'Назад',
        arrowNextTitle: 'Вперёд',
        errorMsg: 'Не удалось загрузить изображение',
    });
    lightbox.on('change', () => onChange?.(lightbox.pswp.currIndex));
    lightbox.on('beforeOpen', () => { lightboxOpen = true; });
    lightbox.on('destroy', () => { setTimeout(() => { lightboxOpen = false; }, 0); });
    lightbox.init();
    lightbox.loadAndOpen(index);
}

// Esc внутри лайтбокса не должен закрывать диалог проекта
window.addEventListener('keyup', event => {
    if (lightboxOpen && event.key === 'Escape') event.stopPropagation();
}, true);

// Прячем плашку «Описание», когда окно проекта прокрутили вниз (scroll не всплывает — ловим на захвате)
document.addEventListener('scroll', event => {
    const view = event.target;
    if (!(view instanceof Element) || !view.classList.contains('project-view')) return;
    view.querySelector('.scroll-hint')?.classList.toggle('is-hidden', view.scrollTop > 80);
}, {capture: true, passive: true});

/* ---------- Галерея в карточке проекта ---------- */
function state(gallery) {
    return {
        items: JSON.parse(gallery.dataset.gallery),
        index: Number(gallery.dataset.index || 0),
    };
}

function show(gallery, index) {
    const {items} = state(gallery);
    index = (index + items.length) % items.length;
    gallery.dataset.index = index;

    const main = gallery.querySelector('.gallery__main');
    if (main.getAttribute('src') !== items[index].src) {
        main.classList.add('is-loading');
        main.onload = () => main.classList.remove('is-loading');
        main.src = items[index].src;
    }
    gallery.querySelector('.gallery__counter').textContent = `${index + 1} / ${items.length}`;

    gallery.querySelectorAll('.gallery__thumb').forEach((thumb, i) => {
        const active = i === index;
        thumb.classList.toggle('is-active', active);
        thumb.setAttribute('aria-current', active);
        if (active) thumb.scrollIntoView({block: 'nearest', inline: 'nearest', behavior: 'smooth'});
    });
}

function openFull(gallery) {
    const {items, index} = state(gallery);
    openLightbox(items, index, i => show(gallery, i));
}

document.addEventListener('click', event => {
    // Плашка «Описание» в окне проекта: прокрутка к тексту
    if (event.target.closest('[data-scroll-hint]')) {
        document.querySelector('.project-view__body')?.scrollIntoView({behavior: 'smooth'});
        return;
    }

    // Сетка живых фото: клик сразу открывает полноэкранный просмотр
    const tile = event.target.closest('.photo-grid [data-photo-index]');
    if (tile) {
        const items = JSON.parse(tile.closest('.photo-grid').dataset.photos);
        openLightbox(items, Number(tile.dataset.photoIndex));
        return;
    }

    const gallery = event.target.closest('.gallery');
    if (!gallery) return;
    const {index} = state(gallery);

    if (event.target.closest('[data-gallery-prev]')) show(gallery, index - 1);
    else if (event.target.closest('[data-gallery-next]')) show(gallery, index + 1);
    else if (event.target.closest('[data-gallery-open], .gallery__main')) openFull(gallery);
    else {
        const thumb = event.target.closest('[data-gallery-thumb]');
        if (thumb) show(gallery, Number(thumb.dataset.galleryThumb));
    }
});

// Стрелки клавиатуры листают галерею открытого проекта
document.addEventListener('keydown', event => {
    if (lightboxOpen || event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    if (event.target.closest?.('input, textarea')) return;
    const gallery = document.querySelector('.q-dialog .gallery');
    if (!gallery) return;
    event.preventDefault();
    show(gallery, state(gallery).index + (event.key === 'ArrowLeft' ? -1 : 1));
});

// Свайп по главному фото
let touch = null;
document.addEventListener('touchstart', event => {
    const stage = event.target.closest('.gallery__stage');
    if (stage && event.touches.length === 1) {
        touch = {stage, x: event.touches[0].clientX, y: event.touches[0].clientY};
    }
}, {passive: true});

document.addEventListener('touchend', event => {
    if (!touch) return;
    const dx = event.changedTouches[0].clientX - touch.x;
    const dy = event.changedTouches[0].clientY - touch.y;
    const gallery = touch.stage.closest('.gallery');
    touch = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) {
        show(gallery, state(gallery).index + (dx < 0 ? 1 : -1));
    }
}, {passive: true});

/* ---------- Копирование в буфер ---------- */
function toast(message) {
    const el = Object.assign(document.createElement('div'), {className: 'toast', textContent: message});
    el.setAttribute('role', 'status');
    document.body.append(el);
    setTimeout(() => el.classList.add('is-hiding'), 1600);
    setTimeout(() => el.remove(), 2000);
}

window.copyText = async (text, message) => {
    try {
        await navigator.clipboard.writeText(text);
        toast(message);
    } catch {
        toast(text);
    }
};
