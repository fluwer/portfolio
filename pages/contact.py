from nicegui import ui


def content():
    with ui.element('section').props('id=contact').classes('py-10 w-full bg-medium-blue rounded'):
        with ui.column().classes('max-w-6xl mx-auto px-6'):
            # Заголовок
            with ui.column().classes('items-center w-full'):
                ui.label('Свяжитесь со мной').classes('text-4xl font-bold text-center mb-8')

            with ui.grid(columns=2).classes('w-full gap-6'):
                # Левая колонка: Контактная информация
                with ui.card().classes('p-6 rounded-xl bg-slate-800 text-white'):
                    ui.label('Контактная информация').classes('text-xl font-semibold mb-4 text-white')
                    contact_detail('email', 'Email', 'flashkoshnik@gmail.com', 'mailto:flashkoshnik@gmail.com')
                    contact_detail('phone', 'Телефон', '+7 (999) 205-75-51', 'tel:+79992057551')
                    contact_detail('location_on', 'Локация', 'Санкт-Петербург, Россия')

                # Правая колонка: Форма
                with ui.card().classes('p-6 rounded-xl bg-dark-blue'):
                    with ui.column().classes('gap-4'):
                        # Имя и Email в строку
                        with ui.grid(columns=2).classes('gap-4'):
                            ui.input(placeholder='Имя').props(
                                'outlined dense color=white input-class=text-white'
                            ).classes('bg-gray-800 text-white rounded-md')

                            ui.input(placeholder='Email').props(
                                'type=email outlined dense color=white input-class=text-white'
                            ).classes('bg-gray-800 text-white rounded-md')

                        # Тема
                        ui.input(placeholder='Тема').props(
                            'outlined dense color=white input-class=text-white'
                        ).classes('w-full bg-gray-800 text-white rounded-md')

                        # Сообщение
                        ui.textarea(placeholder='Сообщение').props(
                            'rows=5 outlined dense color=white input-class=text-white'
                        ).classes('w-full bg-gray-800 text-white rounded-md')

                        # Кнопка
                        with ui.row().classes('justify-end mt-4'):
                            ui.button('Отправить сообщение', icon='send', color="flat").classes(
                                'bg-coral hover:bg-burgundy text-white px-6 py-2')


def contact_detail(icon: str, title: str, value: str, link: str = None):
    with ui.row().classes('items-start gap-4 py-3'):
        ui.icon(icon).classes('text-coral text-3xl')
        with ui.column().classes('gap-0'):
            ui.label(title).classes('text-base font-medium text-white')
            if link:
                ui.link(value, link).classes('text-gray-300 hover:text-coral text-sm')
            else:
                ui.label(value).classes('text-gray-300 text-sm')
