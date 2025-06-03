from nicegui import ui


def content():
    with ui.element('section').props('id=home').classes('py-10 w-50% rounded'):
        with ui.row().classes('items-center gap-16'):
            with ui.column().classes('max-w-md'):
                ui.label('Привет, я Ренат!').classes('text-4xl font-bold mb-4 text-coral')
                ui.markdown(
                    """Fullstack разработчик с 5+ годами опыта в C# и Python. Специализируюсь на Unity 
                    и веб-разработке с FastAPI. Создаю масштабируемые игровые и бизнес-приложения, 
                    интегрирую современные технологии для эффективных решений. В фокусе — веб-разработка
                    и компьютерные игры."""
                ).classes('text-base mb-6 text-white')

            ui.image('assets/images/avatar.jpg').classes('w-64 h-64 rounded-full shadow-xl border-4 border-burgundy')
