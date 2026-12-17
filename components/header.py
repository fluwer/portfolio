from nicegui import ui

from components.link import link
from data import contacts

NAV = [
    ('about', 'Обо мне'),
    ('projects', 'Проекты'),
    ('skills', 'Навыки'),
    ('sound', 'Музыка'),
    ('contact', 'Контакты'),
]


def create_header():
    with ui.element('nav').classes('nav').props('aria-label="Основная навигация"'):
        with link('#home', 'nav__brand'):
            ui.html('<img src="/assets/images/logo.png" alt="">')
            ui.label('Ренат Аюпов')

        with ui.element('div').classes('nav__links'):
            for section_id, label in NAV:
                with link(f'#{section_id}', 'nav__link'):
                    ui.label(label)

        with link(contacts.TELEGRAM, 'btn btn-accent nav__cta', new_tab=True):
            ui.label('Написать')

        with ui.button(icon='menu').props('flat round aria-label="Меню"').classes('nav__menu icon-btn'):
            # Пункты — обычные ссылки (QItem с href), чтобы якоря скроллили без сервера
            with ui.menu().props('anchor="bottom right" self="top right" :offset="[0, 12]" auto-close') \
                    .classes('mobile-menu'):
                for section_id, label in NAV:
                    ui.menu_item(label).props(f'href="#{section_id}"')
                ui.menu_item('Написать в Telegram').props(f'href="{contacts.TELEGRAM}" target=_blank') \
                    .classes('text-[var(--accent)]')
