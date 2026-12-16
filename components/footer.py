from datetime import date

from nicegui import ui

from components import icons
from data import contacts

SOCIALS = [
    ('GitHub', contacts.GITHUB, icons.GITHUB),
    ('Telegram', contacts.TELEGRAM, icons.TELEGRAM),
    ('VK', contacts.VK, icons.VK),
    ('SoundCloud', contacts.SOUNDCLOUD, icons.SOUNDCLOUD),
]


def socials():
    with ui.element('div').classes('socials'):
        for name, url, icon in SOCIALS:
            ui.html(f'<a class="social" href="{url}" target="_blank" rel="noopener" aria-label="{name}" '
                    f'title="{name}">{icon}</a>')


def create_footer():
    with ui.element('footer').classes('footer'):
        with ui.element('div').classes('container footer__row'):
            ui.label(f'© {date.today().year} Ренат Аюпов · Сделано на Python и NiceGUI')
            socials()
