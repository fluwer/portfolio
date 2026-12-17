from html import escape

from nicegui import ui

from components.gallery import gallery
from components.link import link
from schemas.project import ProjectSchema
from utils.images import thumb

VISIBLE_TAGS = 3


def create_project_card(project: ProjectSchema, siblings: list[ProjectSchema]):
    """Карточка в сетке. siblings — проекты текущего фильтра, по ним листается окно проекта."""
    index = siblings.index(project)
    with ui.element('article').classes('project-card glass lift reveal') \
            .props('tabindex=0 role=button') \
            .on('click', lambda: open_project(siblings, index)) \
            .on('keydown.enter', lambda: open_project(siblings, index)):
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


def open_project(projects: list[ProjectSchema], index: int):
    """Полноэкранное окно проекта с переключением на соседние проекты."""
    state = {'index': index}

    def step(delta: int):
        state['index'] = (state['index'] + delta) % len(projects)
        view.refresh()
        ui.run_javascript("document.querySelector('.project-view')?.scrollTo({top: 0})")

    @ui.refreshable
    def view():
        project = projects[state['index']]
        with ui.element('header').classes('project-view__top'):
            with ui.element('div').classes('project-view__title'):
                ui.label(project.category.value).classes('eyebrow')
                ui.label(project.title).classes('h3')
            with ui.element('div').classes('project-view__controls'):
                if len(projects) > 1:
                    ui.label(f'{state["index"] + 1} / {len(projects)}').classes('project-view__counter')
                    ui.button(icon='chevron_left', on_click=lambda: step(-1)) \
                        .props('flat round aria-label="Предыдущий проект"').classes('icon-btn')
                    ui.button(icon='chevron_right', on_click=lambda: step(1)) \
                        .props('flat round aria-label="Следующий проект"').classes('icon-btn')
                ui.button(icon='close', on_click=dialog.close) \
                    .props('flat round aria-label="Закрыть"').classes('icon-btn project-view__close')

        with ui.element('div').classes('project-view__container'):
            gallery(project.images, project.title)

            with ui.element('div').classes('project-view__body'):
                with ui.element('div').classes('project-view__main'):
                    ui.label('О проекте').classes('project-view__label')
                    ui.markdown(project.description).classes('prose')

                with ui.element('aside').classes('project-view__aside'):
                    if project.links:
                        with ui.element('div').classes('project-view__links'):
                            for i, item in enumerate(project.links):
                                with link(item.url, 'btn ' + ('btn-accent' if i == 0 else 'btn-ghost'),
                                          new_tab=True):
                                    ui.icon(item.icon)
                                    ui.label(item.label)
                    with ui.element('div'):
                        ui.label('Стек').classes('project-view__label')
                        with ui.element('div').classes('project-card__tags'):
                            for tech in project.technologies:
                                ui.label(tech).classes('chip chip--accent')

        # Галерея занимает первый экран: подсказываем, что ниже есть описание (логика — app.js)
        ui.html('<button type="button" class="scroll-hint" data-scroll-hint>'
                'Описание <span class="material-icons">arrow_downward</span></button>')

    with ui.dialog().props('maximized transition-show="slide-up" transition-hide="slide-down"') \
            .classes('project-dialog') as dialog, ui.element('div').classes('project-view'):
        view()

    dialog.on('hide', dialog.delete)
    dialog.open()
