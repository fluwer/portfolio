from nicegui import ui

from schemas.project import ProjectSchema


def create_project_card(project: ProjectSchema):
    # Основные классы для контейнера
    container_classes = "flex flex-1 w-full"

    with ui.card().classes('w-full bg-transparent shadow-4 border-none rounded-none'):  # shadow-4
        with ui.row().classes(container_classes):
            # Карусель изображений
            with ui.column().classes('w-1/2'):
                # Создаем карусель с анимацией, стрелками и навигацией
                with ui.carousel(
                        animated=True,
                        arrows=True,
                        navigation=True
                ).classes('w-full').props('control-color="coral"').style('height: 400px;'):
                    for img_src in project.images:
                        with ui.carousel_slide().classes('p-0 bg-dark-blue').style(
                                'height: 100%; '
                                'display: flex; '
                                'align-items: center; '
                                'justify-content: center;'):
                            ui.image(img_src).classes('max-h-full max-w-full object-contain')

            # Описание проекта
            with ui.column().classes('w-1/2 p-6 text-white flex flex-1 bg-dark-blue rounded'):
                ui.label(project.title).classes('text-2xl font-bold text-coral mb-3')
                ui.markdown(project.description).classes('text-gray-200 mb-4 flex-grow html-content')

                # Технологии
                with ui.column().classes('mb-4'):
                    # ui.label('Использованные технологии:').classes('font-medium text-coral mb-1')
                    # ui.markdown(f'`{technologies}`').classes("text-sm")
                    with ui.row().classes('gap-2 flex-wrap'):
                        for tech in project.technologies.split(','):
                            ui.label(tech.strip()).classes(
                                'text-sm px-3 py-1 rounded bg-gray-800 text-white'
                            )

                # Кнопки
                with ui.row().classes('gap-3'):
                    if project.demo_url:
                        ui.button('Демо', icon='visibility', color="flat").classes(
                            'bg-burgundy hover:bg-coral text-white px-4 py-2'
                        ).on('click',
                             lambda e=None, url=project.demo_url: ui.run_javascript(f"window.open('{url}', '_blank')"))
                    if project.source_url:
                        ui.button('Исходный код', icon='code', color="flat").classes(
                            'bg-coral hover:bg-burgundy text-white px-4 py-2'
                        ).on('click', lambda e=None, url=project.source_url: ui.run_javascript(
                            f"window.open('{url}', '_blank')"))
