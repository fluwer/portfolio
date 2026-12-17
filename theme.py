from pathlib import Path

from nicegui import ui

ASSETS = Path(__file__).parent / 'assets'
FONTS = ('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700'
         '&family=Unbounded:wght@500;600;700&display=swap')
PHOTOSWIPE_CSS = 'https://cdn.jsdelivr.net/npm/photoswipe@5.4.4/dist/photoswipe.css'


def asset(path: str) -> str:
    """URL ассета с версией по mtime — браузер не держит старый кэш после деплоя."""
    return f'/assets/{path}?v={int((ASSETS / path).stat().st_mtime)}'


def apply_theme():
    ui.colors(primary='#f2775d', secondary='#7d4e78', accent='#ffb39a', positive='#4ade80', dark='#09090d')
    ui.add_head_html(f'''
        <meta name="description" content="Ренат Аюпов, fullstack-разработчик. Python, FastAPI, C#, Unity.">
        <meta name="theme-color" content="#09090d">
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link rel="stylesheet" href="{FONTS}">
        <link rel="stylesheet" href="{PHOTOSWIPE_CSS}">
        <link rel="stylesheet" href="{asset('css/app.css')}">
        <script type="module" src="{asset('js/app.js')}"></script>
        <script type="module" src="{asset('js/winter.js')}"></script>
        <script>{WINTER_INIT}</script>
    ''')


# Ставит класс winter до отрисовки, чтобы лампочки не «вспыхивали» после загрузки.
# Выбор посетителя хранится в localStorage; если его нет — зима с декабря по февраль.
WINTER_INIT = '''
(() => {
    let saved = null;
    try { saved = localStorage.getItem('winter'); } catch {}
    const month = new Date().getMonth();
    const on = saved === null ? (month === 11 || month <= 1) : saved === '1';
    document.documentElement.classList.toggle('winter', on);
})();
'''
