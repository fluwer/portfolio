from nicegui import ui, app
from components.header import create_header
from components.footer import create_footer
from pages import home, projects, skills, contact

app.add_static_files(url_path='/assets', local_directory='assets')
ui.add_head_html('<title>Мой Портфолио</title>')
ui.add_head_html('<meta name="viewport" content="width=device-width, initial-scale=1">')
ui.add_head_html('<link rel="stylesheet" href="/assets/css/custom.css">')

# Основной контейнер
with ui.column().classes('w-full min-h-screen relative'):
    create_header()

    with ui.column().classes(
            'w-full p-4 pt-6 flex-1 items-center justify-center'):
        home.content()
        projects.content()
        skills.content()
        contact.content()

    create_footer()

ui.run(title="Портфолио", dark=False, reload=False)
