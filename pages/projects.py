from collections import Counter

from nicegui import ui
from components.project_card import create_project_card
from schemas.project import projects, Category
from utils.music_soundcloud import muz1, muz2, muz3, muz4, muz5, muz6


def content():
    # 1) Считаем проекты по категориям
    counts = Counter(p.category for p in projects)
    counts[Category.ALL] = len(projects)

    # 2) Строим отображение "label -> enum"
    label_map = {
        f"{cat.value} ({counts.get(cat, 0)})": cat
        for cat in Category
    }
    options = list(label_map.keys())
    # значение по умолчанию — "Все (N)"
    selected_label = f"{Category.ALL.value} ({counts[Category.ALL]})"

    with ui.element("section").props("id=projects").classes(
            "py-10 w-full bg-medium-blue rounded"
    ):
        with ui.row().classes(
                "items-center justify-center w-full max-w-3xl mx-auto mb-6 gap-6"
        ):
            ui.label("Мои проекты").classes("text-4xl font-bold text-coral")

            # 3) простой select по строковым меткам
            category_select = ui.select(
                options=options,
                value=selected_label,
                on_change=lambda e: update_project_grid(label_map[e.value]),
            ).classes("w-64 custom-white-select").props("outlined")

        # Контейнер для проектов
        outer_container = ui.column().classes("gap-2 w-full px-4")

        # 4) фильтрация по enum, полученному из label_map
        def update_project_grid(category_enum: Category):
            outer_container.clear()
            filtered_projects = [
                p for p in projects
                if category_enum == Category.ALL or p.category == category_enum
            ]
            with outer_container:
                with ui.column().classes("gap-2 w-full"):
                    for project in filtered_projects:
                        create_project_card(project)

        update_project_grid(label_map[selected_label])

        # Саунд-дизайн
        ui.label("Саунд-дизайн").classes(
            "text-4xl font-bold mb-4 text-center text-coral mb-4 m-10"
        )
        with ui.grid(columns=3).classes("gap-2 w-full p-4"):
            for muz in [muz1, muz2, muz3, muz4, muz5, muz6]:
                with ui.card().classes("bg-dark-blue shadow-4 p-2 max-w-4xl"):
                    ui.html(muz).classes("w-full")
