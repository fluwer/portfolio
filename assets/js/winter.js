/* Зимняя атмосфера: гирлянды у навигации и по бокам контента, снег.
   Провода с лампочками видны всегда; класс html.winter зажигает лампочки и включает снег.
   Начальный класс ставит инлайн-скрипт в <head> (theme.py), здесь только переключение. */

const SVG = 'http://www.w3.org/2000/svg';
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

const isWinter = () => document.documentElement.classList.contains('winter');

/* Разметку рисует NiceGUI после загрузки скрипта — ждём нужный элемент */
function onReady(selector, callback) {
    const found = document.querySelector(selector);
    if (found) return callback(found);
    const observer = new MutationObserver(() => {
        const element = document.querySelector(selector);
        if (element) {
            observer.disconnect();
            callback(element);
        }
    });
    observer.observe(document.body, {childList: true, subtree: true});
}

/* Детерминированный генератор случайных чисел (mulberry32): при пересчёте
   гирлянда остаётся той же, а не перескакивает в новое положение */
function random(seed) {
    let s = seed | 0;
    return () => {
        s = s + 0x6D2B79F5 | 0;
        let t = Math.imul(s ^ s >>> 15, 1 | s);
        t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
        return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
}

const between = (rand, a, b) => a + rand() * (b - a);
const f = n => n.toFixed(1);

function bulb(x, y, angle, rand, twinkle = true) {
    const el = document.createElement('i');
    el.className = twinkle ? 'bulb bulb--twinkle' : 'bulb';
    el.style.cssText =
        `left:${f(x)}px;top:${f(y)}px;--r:${f(angle)}deg;` +
        `--d:${(-rand() * 4).toFixed(2)}s;--t:${(2.2 + rand() * 2.8).toFixed(2)}s`;
    return el;
}

function wire(width, height, d) {
    const svg = document.createElementNS(SVG, 'svg');
    svg.setAttribute('class', 'garland__wire');
    svg.setAttribute('width', width);
    svg.setAttribute('height', height);
    svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
    const path = document.createElementNS(SVG, 'path');
    path.setAttribute('d', d);
    svg.append(path);
    return svg;
}

/* Лампочки вдоль пути: путь уже должен быть в документе, иначе длину не посчитать */
function bulbsAlong(path, spacing, rand, twinkleShare) {
    const total = path.getTotalLength();
    const bulbs = [];
    for (let s = between(rand, 0, spacing); s < total; s += spacing * between(rand, 0.7, 1.3)) {
        const {x, y} = path.getPointAtLength(s);
        // Лампочки висят под своим весом, но каждая чуть по-своему
        bulbs.push(bulb(x, y, between(rand, -32, 32), rand, rand() < twinkleShare));
    }
    return bulbs;
}

/* ---------- Гирлянда под навигацией: неровные фестоны ---------- */
const NAV_INSET = 26;

function drawNavGarland(nav) {
    let garland = nav.querySelector('.garland--nav');
    if (!garland) {
        garland = document.createElement('div');
        garland.className = 'garland garland--nav';
        garland.setAttribute('aria-hidden', 'true');
        nav.append(garland);
    }
    const width = nav.clientWidth - NAV_INSET * 2;
    if (width <= 0) return;

    const rand = random(7);
    // Точки крепления на разном расстоянии, провисание разной глубины
    const stops = [0];
    while (stops.at(-1) < width) stops.push(stops.at(-1) + between(rand, 70, 150));
    const scale = width / stops.at(-1);
    let d = `M0 ${f(between(rand, -2, 3))}`;
    for (let i = 1; i < stops.length; i++) {
        const x0 = stops[i - 1] * scale;
        const x1 = stops[i] * scale;
        const sag = between(rand, 10, 24);
        d += ` Q${f((x0 + x1) / 2 + between(rand, -12, 12))} ${f(sag * 2)} ${f(x1)} ${f(between(rand, -2, 3))}`;
    }
    const svg = wire(width, 56, d);
    garland.replaceChildren(svg);
    garland.append(...bulbsAlong(svg.firstChild, 34, rand, 1));
}

/* ---------- Гирлянды по странице: две нити обвивают блоки ряд за рядом ---------- */
const WRAPPED = '.site-main :is(.fact, .photo-tile, .project-card, .skill-card, .track, .contact-card)';
const GAP = 7;  // зазор между проводом и краем блока

/* Положение блока на странице без учёта transform (анимации появления его сдвигают) */
function pageBox(el) {
    let left = 0;
    let top = 0;
    for (let node = el; node; node = node.offsetParent) {
        left += node.offsetLeft;
        top += node.offsetTop;
    }
    return {left, top, right: left + el.offsetWidth, bottom: top + el.offsetHeight, height: el.offsetHeight};
}

/* Блоки, стоящие на одной высоте, образуют ряд */
function blockRows() {
    const boxes = [...document.querySelectorAll(WRAPPED)]
        .filter(el => el.offsetWidth && el.offsetHeight)
        .map(pageBox)
        .sort((a, b) => a.top - b.top || a.left - b.left);
    const rows = [];
    for (const box of boxes) {
        const row = rows.at(-1);
        if (row && Math.abs(box.top - row[0].top) < 24) row.push(box);
        else rows.push([box]);
    }
    rows.forEach(row => row.sort((a, b) => a.left - b.left));
    return rows;
}

class WirePath {
    constructor(x, y) {
        this.d = `M${f(x)} ${f(y)}`;
        this.x = x;
        this.y = y;
    }

    to(command, x, y) {
        this.d += command;
        this.x = x;
        this.y = y;
        return this;
    }

    /* Лежит на краю блока: почти прямо, с лёгкой неровностью */
    lay(x, y, rand) {
        const mx = (this.x + x) / 2 + between(rand, -4, 4);
        const my = (this.y + y) / 2 + between(rand, -4, 4);
        return this.to(` Q${f(mx)} ${f(my)} ${f(x)} ${f(y)}`, x, y);
    }

    /* Провисает между опорами */
    sag(x, y, depth, rand) {
        const mx = (this.x + x) / 2 + between(rand, -8, 8);
        return this.to(` Q${f(mx)} ${f(Math.max(this.y, y) + depth)} ${f(x)} ${f(y)}`, x, y);
    }

    /* Переход к следующему ряду через поле сбоку от контента */
    swing(x, y, gutter, rand) {
        const dy = y - this.y;
        const c1 = this.y + dy * between(rand, 0.2, 0.4);
        const c2 = this.y + dy * between(rand, 0.6, 0.8);
        return this.to(` C${f(gutter)} ${f(c1)} ${f(gutter + between(rand, -10, 10))} ${f(c2)} ${f(x)} ${f(y)}`, x, y);
    }

    /* Петля: опорные точки «перехлёстнуты», кривая пересекает сама себя */
    curl(r, side) {
        const {x, y} = this;
        return this.to(
            ` C${f(x + side * 1.4 * r)} ${f(y + 2.3 * r)} ${f(x - side * 1.4 * r)} ${f(y - 1.3 * r)} ${f(x)} ${f(y + r)}`,
            x, y + r,
        );
    }
}

/* Одна нить, которая петляет вниз по странице и обвивает блоки.
   mode — с какого края она начинает цепляться: 'top' (сверху блоков) или 'bottom' (снизу).
   В каждом ряду нить:
   - касается блоков в случайных точках и провисает между ними: над блоком чуть-чуть,
     над промежутком между блоками глубоко;
   - иногда огибает бок блока и переходит на другой край (сверху вниз или наоборот);
   - в конце ряда огибает дальний угол и уходит к следующему ряду через поле сбоку,
     а внутри одной сетки иногда наискосок через промежуток между рядами;
   - некоторые ряды пропускает, спускаясь мимо по полю. */
function strandPath(rows, mode, bounds, rand) {
    let side = mode === 'top' ? 1 : -1;  // где сейчас нить: +1 слева, −1 справа
    const sideX = s => (s > 0 ? bounds.left : bounds.right);
    const gutter = s => sideX(s) + between(rand, -10, 10);
    const path = new WirePath(sideX(side), bounds.top);
    const skipChance = mode === 'top' ? 0.15 : 0.4;

    rows.forEach((row, r) => {
        const rowTop = Math.min(...row.map(b => b.top));
        const rowBottom = Math.max(...row.map(b => b.bottom));

        if (r > 0 && r < rows.length - 1 && rand() < skipChance) {
            path.swing(sideX(side), rowBottom + GAP + between(rand, 0, 12), gutter(side), rand);
            return;
        }

        const prev = rows[r - 1];
        const rowGap = prev ? rowTop - Math.max(...prev.map(b => b.bottom)) : Infinity;
        const cross = rowGap < 60 && rand() < 0.35;
        const dir = cross ? -side : side;  // +1 — ряд проходится слева направо

        const blocks = dir > 0 ? row : [...row].reverse();
        const near = b => (dir > 0 ? b.left - GAP : b.right + GAP);
        const far = b => (dir > 0 ? b.right + GAP : b.left - GAP);
        const first = blocks[0];
        const last = blocks.at(-1);
        let edge = mode;
        const edgeY = b => (edge === 'top' ? b.top - GAP : b.bottom + GAP);

        // Вход в ряд
        if (cross) {
            path.sag(near(first), first.top - GAP + between(rand, -2, 4), between(rand, 6, 18), rand);
        } else {
            const y = edge === 'top' || rand() < 0.3
                ? first.top - GAP + between(rand, -2, 6)
                : first.top + first.height * between(rand, 0.15, 0.5);
            path.swing(near(first), y, gutter(side), rand);
        }
        if (edge === 'bottom') {
            if (rand() < 0.5) path.curl(between(rand, 11, 17), -dir);
            path.lay(near(first), first.bottom + GAP, rand);
        }

        let touched = first;
        blocks.forEach((b, i) => {
            // Огибает ближний бок блока и переходит на другой край
            if (i > 0 && rand() < 0.3) {
                const from = edgeY(b);
                edge = edge === 'top' ? 'bottom' : 'top';
                const to = edgeY(b);
                path.sag(near(b), from, between(rand, 16, 36), rand);
                path.lay(near(b) - dir * between(rand, 0, 6), (from + to) / 2 + between(rand, -12, 12), rand);
                if (rand() < 0.4) path.curl(between(rand, 10, 15), -dir);
                path.lay(near(b), to, rand);
                touched = b;
            }

            const count = i === 0 || i === blocks.length - 1 || rand() < 0.6 ? (rand() < 0.3 ? 2 : 1) : 0;
            const xs = Array.from({length: count}, () => between(rand, b.left + 14, b.right - 14))
                .sort((a, c) => (dir > 0 ? a - c : c - a));
            for (const x of xs) {
                const depth = touched !== b
                    ? between(rand, 24, edge === 'top' ? 60 : 40)
                    : between(rand, 8, 26);
                path.sag(x, edgeY(b) + between(rand, -2, 5), depth, rand);
                touched = b;
            }
        });

        // Огибает дальний угол последнего блока и спускается по его боку
        path.sag(far(last), edgeY(last) + between(rand, -2, 4), between(rand, 4, 14), rand);
        if (edge === 'top') {
            path.lay(far(last) + dir * between(rand, 0, 8), last.top + last.height * between(rand, 0.35, 0.6), rand);
            if (rand() < 0.5) path.curl(between(rand, 11, 17), dir);
            path.lay(far(last), last.bottom + GAP, rand);
        }
        side = -dir;
    });

    // Хвост уходит вниз по полю до конца контента
    path.swing(sideX(side), bounds.bottom, gutter(side), rand);
    return path.d;
}

let pageGarland = null;

function drawPageGarlands() {
    const main = document.querySelector('.site-main');
    const content = document.querySelector('.site-main .container');
    if (!main || !content) return;

    if (!pageGarland) {
        pageGarland = document.createElement('div');
        pageGarland.className = 'garland garland--page';
        pageGarland.setAttribute('aria-hidden', 'true');
        document.body.append(pageGarland);
    }
    // На телефоне полей нет: гирлянда закрывала бы текст, остаётся только у навигации
    if (innerWidth < 760) {
        pageGarland.replaceChildren();
        return;
    }

    const box = pageBox(content);
    const padding = parseFloat(getComputedStyle(content).paddingLeft);
    const width = document.documentElement.clientWidth;
    const mainBox = pageBox(main);
    const bounds = {
        left: Math.max(12, box.left + padding - GAP - 22),
        right: Math.min(width - 12, box.right - padding + GAP + 22),
        top: mainBox.top + 96,
        bottom: mainBox.bottom - 40,
    };
    const rows = blockRows();
    if (!rows.length) return;

    const height = bounds.bottom + 60;
    pageGarland.style.height = `${height}px`;
    const svg = document.createElementNS(SVG, 'svg');
    svg.setAttribute('class', 'garland__wire');
    svg.setAttribute('width', width);
    svg.setAttribute('height', height);
    pageGarland.replaceChildren(svg);

    const bulbs = [];
    ['top', 'bottom'].forEach((mode, i) => {
        const path = document.createElementNS(SVG, 'path');
        path.setAttribute('d', strandPath(rows, mode, bounds, random(101 + i * 57)));
        svg.append(path);
        // Мерцает примерно каждая третья лампочка: так живее и дешевле для браузера
        bulbs.push(...bulbsAlong(path, i === 0 ? 74 : 92, random(303 + i * 11), 0.3));
    });
    pageGarland.append(...bulbs);
}

/* ---------- Снег ---------- */
let snow = null;

function startSnow() {
    if (snow || reducedMotion.matches) return;
    const canvas = document.createElement('canvas');
    canvas.className = 'snow';
    canvas.setAttribute('aria-hidden', 'true');
    document.body.append(canvas);
    const ctx = canvas.getContext('2d');

    let width = 0;
    let height = 0;
    let flakes = [];
    const resize = () => {
        const dpr = Math.min(devicePixelRatio || 1, 2);
        width = innerWidth;
        height = innerHeight;
        canvas.width = width * dpr;
        canvas.height = height * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        const count = width < 760 ? 60 : 140;
        while (flakes.length < count) flakes.push(newFlake(true));
        flakes.length = count;
    };
    const newFlake = (anywhere) => {
        const r = 0.8 + Math.random() * 2.4;
        return {
            x: Math.random() * width,
            y: anywhere ? Math.random() * height : -r * 2,
            r,
            vy: 0.25 + r * 0.22 + Math.random() * 0.3,
            drift: 0.3 + Math.random() * 0.6,
            phase: Math.random() * Math.PI * 2,
            alpha: 0.35 + Math.random() * 0.5,
        };
    };

    let frame = 0;
    let last = performance.now();
    const tick = now => {
        const dt = Math.min(3, (now - last) / 16.7);
        last = now;
        ctx.clearRect(0, 0, width, height);
        ctx.fillStyle = '#fff';
        for (let i = 0; i < flakes.length; i++) {
            const f = flakes[i];
            f.phase += 0.012 * dt;
            f.y += f.vy * dt;
            f.x += Math.sin(f.phase) * f.drift * dt * 0.5;
            if (f.y - f.r > height) flakes[i] = newFlake(false);
            ctx.globalAlpha = f.alpha;
            ctx.beginPath();
            ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
            ctx.fill();
        }
        frame = requestAnimationFrame(tick);
    };
    const onVisibility = () => {
        cancelAnimationFrame(frame);
        if (!document.hidden) {
            last = performance.now();
            frame = requestAnimationFrame(tick);
        }
    };

    resize();
    addEventListener('resize', resize);
    document.addEventListener('visibilitychange', onVisibility);
    frame = requestAnimationFrame(tick);

    snow = () => {
        cancelAnimationFrame(frame);
        removeEventListener('resize', resize);
        document.removeEventListener('visibilitychange', onVisibility);
        canvas.remove();
    };
}

function stopSnow() {
    snow?.();
    snow = null;
}

/* ---------- Переключатель ---------- */
function apply(on) {
    document.documentElement.classList.toggle('winter', on);
    document.querySelectorAll('[data-winter-toggle]').forEach(button => button.setAttribute('aria-pressed', on));
    if (on) startSnow();
    else stopSnow();
}

document.addEventListener('click', event => {
    if (!event.target.closest('[data-winter-toggle]')) return;
    const on = !isWinter();
    try { localStorage.setItem('winter', on ? '1' : '0'); } catch {}
    apply(on);
});

reducedMotion.addEventListener?.('change', () => apply(isWinter()));

/* ---------- Запуск ---------- */
onReady('[data-winter-toggle]', () => apply(isWinter()));

onReady('.nav', nav => {
    drawNavGarland(nav);
    new ResizeObserver(() => drawNavGarland(nav)).observe(nav);
});

onReady('.site-main .container', () => {
    let pending = 0;
    const redraw = () => {
        cancelAnimationFrame(pending);
        pending = requestAnimationFrame(drawPageGarlands);
    };
    redraw();
    // Высота страницы меняется: фильтр проектов, ленивые картинки, шрифты
    new ResizeObserver(redraw).observe(document.querySelector('.site-main'));
    addEventListener('resize', redraw);
});
