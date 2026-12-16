from nicegui import ui


def link(href: str, classes: str = '', *, new_tab: bool = False) -> ui.element:
    """Обычный <a> без стилей ui.link (подчёркивание, синий цвет)."""
    element = ui.element('a').classes(classes).props(f'href="{href}"')
    if new_tab:
        element.props('target=_blank rel=noopener')
    return element
