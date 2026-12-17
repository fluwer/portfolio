import os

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
    with ui.element('main'):
        home.content()
        about.content()
        projects.content()
        skills.content()
        sound.content()
        contact.content()
    create_footer()


ui.run(
    title='Ренат Аюпов, портфолио',
    favicon='assets/images/logo.png',
    dark=True,
    language='ru',
    port=int(os.getenv('PORT', 8080)),
    reload=False,
)
