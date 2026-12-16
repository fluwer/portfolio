from html import escape

from nicegui import ui

from components.gallery import gallery
from components.link import link
from schemas.project import ProjectSchema
from utils.images import thumb

VISIBLE_TAGS = 3


def create_project_card(project: ProjectSchema):
    with ui.element('article').classes('project-card glass lift reveal') \
            .props('tabindex=0 role=button') \
            .on('click', lambda: open_project(project)) \
            .on('keydown.enter', lambda: open_project(project)):
        with ui.element('div').classes('project-card__cover'):
            ui.html(f'<img src="{thumb(project.images[0])}" alt="{escape(project.title)}" loading="lazy">') \
                .classes('w-full h-full')
            ui.html(f'<span class="material-icons">photo_library</span>{len(project.images)}') \
                .classes('project-card__count')

        with ui.element('div').classes('project-card__body'):
            ui.label(project.category.value).classes('eyebrow')
            ui.label(project.title).classes('h3')
            ui.label(project.summary).classes('project-card__summary')
            with ui.element('div').classes('project-card__tags'):
                for tech in project.technologies[:VISIBLE_TAGS]:
                    ui.label(tech).classes('chip')
                hidden = len(project.technologies) - VISIBLE_TAGS
                if hidden > 0:
                    ui.label(f'+{hidden}').classes('chip')
            ui.html('Подробнее <span class="material-icons">arrow_forward</span>').classes('project-card__more')


def open_project(project: ProjectSchema):
    with ui.dialog().props('transition-show="jump-up" transition-hide="fade"').classes('project-dialog') as dialog, \
            ui.card().classes('project-dialog__card'):
        with ui.element('div').classes('project-dialog__top'):
            with ui.element('div').classes('min-w-0'):
                ui.label(project.category.value).classes('eyebrow')
                ui.label(project.title).classes('h3 mt-1')
            ui.button(icon='close', on_click=dialog.close).props('flat round aria-label="Закрыть"') \
                .classes('icon-btn shrink-0')

        with ui.element('div').classes('project-dialog__content'):
            gallery(project.images, project.title)

            with ui.element('div').classes('project-dialog__aside'):
                if project.links:
                    with ui.element('div').classes('project-dialog__links'):
                        for i, item in enumerate(project.links):
                            with link(item.url, 'btn ' + ('btn-accent' if i == 0 else 'btn-ghost'), new_tab=True):
                                ui.icon(item.icon)
                                ui.label(item.label)
                with ui.element('div'):
                    ui.label('Стек').classes('project-dialog__label')
                    with ui.element('div').classes('project-card__tags'):
                        for tech in project.technologies:
                            ui.label(tech).classes('chip chip--accent')
                with ui.element('div'):
                    ui.label('О проекте').classes('project-dialog__label')
                    ui.markdown(project.description).classes('prose')

    dialog.on('hide', dialog.delete)
    dialog.open()
