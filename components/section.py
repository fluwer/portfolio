from nicegui import ui


def section(section_id: str):
    """Секция-якорь страницы с контейнером внутри."""
    with ui.element('section').props(f'id={section_id}').classes('section'):
        return ui.element('div').classes('container')


def section_head(eyebrow: str, title: str, text: str | None = None):
    """Заголовок секции с необязательным абзацем под ним. Возвращает правый слот для доп. контролов."""
    with ui.element('div').classes('section-head reveal'):
        with ui.element('div'):
            ui.label(eyebrow).classes('eyebrow')
            ui.label(title).classes('h2')
            if text:
                ui.label(text).classes('lead section-head__text')
        return ui.element('div')
