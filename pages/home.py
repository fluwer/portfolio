from nicegui import ui

from components.link import link
from data import contacts
from data.projects import projects
from theme import asset


def plural(n: int, one: str, few: str, many: str) -> str:
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


def content():
    with ui.element('section').props('id=home').classes('hero'):
        with ui.element('div').classes('container'):
            with ui.element('div').classes('hero__grid'):
                with ui.element('div'):
                    ui.html('<i></i>Открыт к интересным предложениям').classes('hero__status reveal-in')
                    ui.html('Привет, я <span class="gradient-text">Ренат</span>').classes('h1 reveal-in')
                    ui.label(
                        'Fullstack-разработчик с 5+ годами опыта в Python и C#. Делаю бэкенды на FastAPI, '
                        'Telegram-ботов, бизнес-системы и игры на Unity — от идеи до продакшена.'
                    ).classes('lead mt-6 reveal-in')
                    with ui.element('div').classes('hero__actions reveal-in'):
                        with link('#projects', 'btn btn-accent'):
                            ui.label('Смотреть проекты')
                            ui.icon('arrow_downward')
                        with link(contacts.TELEGRAM, 'btn btn-ghost', new_tab=True):
                            ui.icon('send')
                            ui.label('Написать в Telegram')

                ui.html(f'<img src="{asset("images/avatar.webp")}" alt="Ренат Аюпов" width="600" height="600">') \
                    .classes('hero__avatar')

            count = len(projects)
            with ui.element('div').classes('facts'):
                for value, label in (
                        ('5+', 'лет коммерческой разработки'),
                        (str(count), plural(count, 'проект', 'проекта', 'проектов') + ' в портфолио'),
                        ('5', 'языка: Python, C#, Java, JS, TS'),
                ):
                    with ui.element('div').classes('fact glass reveal'):
                        ui.label(value).classes('fact__value gradient-text')
                        ui.label(label).classes('fact__label')
