from collections import Counter

from nicegui import ui

from components.project_card import create_project_card
from components.section import section, section_head
from data.projects import projects
from schemas.project import Category


def content():
    counts = Counter(p.category for p in projects)
    filters = [(None, 'Все', len(projects))] + [(c, c.value, counts[c]) for c in Category if counts[c]]
    state = {'category': None}

    @ui.refreshable
    def filter_bar():
        with ui.element('div').classes('filters').props('role=tablist'):
            for category, label, count in filters:
                active = state['category'] == category
                with ui.element('button').classes('filter' + (' is-active' if active else '')) \
                        .props(f'type=button role=tab aria-selected={str(active).lower()}') \
                        .on('click', lambda c=category: select(c)):
                    ui.label(label)
                    ui.label(str(count)).classes('filter__count')

    @ui.refreshable
    def grid():
        visible = [p for p in projects if state['category'] in (None, p.category)]
        with ui.element('div').classes('projects-grid'):
            for project in visible:
                create_project_card(project, visible)

    def select(category: Category | None):
        state['category'] = category
        filter_bar.refresh()
        grid.refresh()

    with section('projects'):
        with section_head('Портфолио', 'Мои проекты', 'Ниже проекты, в которых я принимал участие.'):
            filter_bar()
        grid()
