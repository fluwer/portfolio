import os
from pathlib import Path

from nicegui import app, ui

from components.footer import create_footer
from components.header import create_header
from pages import about, contact, home, projects, skills, sound
from theme import apply_theme

app.add_static_files(url_path='/assets', local_directory='assets')


@ui.page('/')
def index():
    apply_theme()
    create_header()
    with ui.element('main').classes('site-main'):
        home.content()
        about.content()
        projects.content()
        skills.content()
        sound.content()
        contact.content()
    create_footer()


ui.run(
    title='Ренат Аюпов, портфолио',
    favicon=Path('assets/images/favicon.svg').read_text(encoding='utf-8'),
    dark=True,
    language='ru',
    port=int(os.getenv('PORT', 8080)),
    reload=False,
)
