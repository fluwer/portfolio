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
            ui.html('<span class="nav__logo" aria-hidden="true">РА</span>')
            ui.label('Ренат Аюпов')

        with ui.element('div').classes('nav__links'):
            for section_id, label in NAV:
                with link(f'#{section_id}', 'nav__link'):
                    ui.label(label)

        with ui.element('div').classes('nav__actions'):
            # Переключатель зимней атмосферы (логика — assets/js/winter.js)
            ui.html('<button type="button" class="winter-toggle" data-winter-toggle aria-pressed="false" '
                    'aria-label="Зимняя атмосфера" title="Зимняя атмосфера">'
                    '<span class="material-icons">ac_unit</span></button>')

            with link(contacts.TELEGRAM, 'btn btn-accent nav__cta', new_tab=True):
                ui.label('Написать')

            mobile_menu()


def mobile_menu():
    with ui.button(icon='menu').props('flat round aria-label="Меню"').classes('nav__menu icon-btn'):
        # Пункты — обычные ссылки (QItem с href), чтобы якоря скроллили без сервера
        with ui.menu().props('anchor="bottom right" self="top right" :offset="[0, 12]" auto-close') \
                .classes('mobile-menu'):
            for section_id, label in NAV:
                ui.menu_item(label).props(f'href="#{section_id}"')
            ui.menu_item('Написать в Telegram').props(f'href="{contacts.TELEGRAM}" target=_blank') \
                .classes('text-[var(--accent)]')
