from nicegui import ui

from components.section import section, section_head
from data.skills import SKILLS


def content():
    with section('skills'):
        section_head('Стек', 'Навыки и инструменты')
        with ui.element('div').classes('bento'):
            for icon, title, skills in SKILLS:
                wide = ' skill-card--wide' if len(skills) > 12 else ''
                with ui.element('div').classes(f'skill-card glass reveal{wide}'):
                    with ui.element('div').classes('skill-card__head'):
                        with ui.element('div').classes('skill-card__icon'):
                            ui.icon(icon)
                        ui.label(title).classes('h3')
                    with ui.element('div').classes('skill-card__chips'):
                        for skill in skills:
                            ui.label(skill).classes('chip')
