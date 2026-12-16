import json

from nicegui import ui

from components import icons
from components.link import link
from components.section import section, section_head
from data import contacts


def card(href: str, icon: str, label: str, value: str, *, primary: bool = False, svg: bool = True):
    icon_html = icon if svg else f'<span class="material-icons">{icon}</span>'
    classes = 'contact-card glass lift reveal' + (' contact-card--primary' if primary else '')
    with link(href, classes, new_tab=href.startswith('http')):
        ui.html(icon_html).classes('contact-card__icon')
        ui.html('<span class="material-icons">north_east</span>').classes('contact-card__arrow')
        with ui.element('div'):
            if primary:
                ui.label('Быстрее всего — в Telegram').classes('h3 mb-3')
                ui.label('Обсудим задачу, сроки и формат работы. Обычно отвечаю в течение дня.') \
                    .classes('muted mb-6 max-w-[36ch]')
            ui.label(label).classes('contact-card__label')
            ui.label(value).classes('contact-card__value')


def content():
    with section('contact'):
        section_head('Контакты', 'Давайте сделаем что-нибудь классное')
        with ui.element('div').classes('contact-grid'):
            card(contacts.TELEGRAM, icons.TELEGRAM, 'Telegram', contacts.TELEGRAM_HANDLE, primary=True)

            with ui.element('div').classes('contact-copy'):
                card(f'mailto:{contacts.EMAIL}', 'mail', 'Email', contacts.EMAIL, svg=False)
                # Копируем на клиенте: после round-trip на сервер браузер может запретить запись в буфер
                ui.button(icon='content_copy') \
                    .on('click', js_handler=f'() => copyText({json.dumps(contacts.EMAIL)}, "Email скопирован")') \
                    .props('flat round size=sm aria-label="Скопировать email"') \
                    .classes('copy-btn icon-btn')

            card(contacts.PHONE_HREF, 'call', 'Телефон', contacts.PHONE, svg=False)
            card(contacts.GITHUB, icons.GITHUB, 'GitHub', contacts.GITHUB_HANDLE)
            card(contacts.VK, icons.VK, 'ВКонтакте', contacts.VK_HANDLE)

        with ui.element('div').classes('flex items-center gap-2 mt-6 muted reveal'):
            ui.icon('location_on')
            ui.label(contacts.LOCATION)
