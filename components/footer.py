from nicegui import ui


def create_footer():
    with ui.row().classes('w-full bg-dark text-white py-8 px-4 md:px-8 rounded'):
        with ui.column().classes('w-full max-w-5xl mx-auto gap-6'):
            # Основное содержимое
            with ui.row().classes('flex-wrap justify-between gap-8'):
                # Информация
                with ui.column().classes('max-w-xs gap-2'):
                    ui.label('Портфолио').classes('text-xl font-bold text-coral')
                    ui.markdown('Создано с ❤️ с помощью Python и NiceGUI').classes('opacity-75')
                    ui.markdown('© 2025 Все права защищены').classes('text-sm opacity-60')

                # Контакты
                with ui.column().classes('gap-2'):
                    ui.label('Контакты').classes('text-lg font-semibold text-coral')
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('mail').classes('text-burgundy')
                        ui.link('flashkoshnik@gmail.com', 'mailto:flashkoshnik@gmail.com').classes('hover:text-coral')
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('phone').classes('text-burgundy')
                        ui.label('+7 (999) 205-75-51')

                # Социальные сети
                with ui.column().classes('gap-2'):
                    ui.label('Соцсети').classes('text-lg font-semibold text-coral')
                    with ui.row().classes('gap-3'):
                        with ui.link(target='https://github.com/fluwer'):
                            ui.html('''
                                <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6 text-white hover:text-coral transition"
                                     viewBox="0 0 24 24" fill="currentColor">
                                  <path d="M12,0.5C5.65,0.5,0.5,5.65,0.5,12c0,5.08,3.29,9.38,7.85,10.9c0.57,0.11,0.78-0.25,0.78-0.55
                                    c0-0.27-0.01-0.99-0.02-1.95c-3.19,0.69-3.87-1.54-3.87-1.54c-0.52-1.32-1.28-1.67-1.28-1.67c-1.05-0.72,0.08-0.7,0.08-0.7
                                    c1.16,0.08,1.77,1.2,1.77,1.2c1.03,1.76,2.7,1.25,3.36,0.96c0.1-0.74,0.4-1.25,0.73-1.54c-2.55-0.29-5.23-1.28-5.23-5.7
                                    c0-1.26,0.45-2.29,1.19-3.1c-0.12-0.29-0.52-1.45,0.11-3.02c0,0,0.97-0.31,3.18,1.18c0.92-0.26,1.9-0.39,2.88-0.39
                                    c0.98,0,1.96,0.13,2.88,0.39c2.2-1.49,3.17-1.18,3.17-1.18c0.63,1.57,0.23,2.73,0.11,3.02c0.74,0.81,1.19,1.84,1.19,3.1
                                    c0,4.43-2.68,5.41-5.24,5.69c0.41,0.36,0.78,1.1,0.78,2.23c0,1.61-0.01,2.91-0.01,3.31c0,0.3,0.21,0.66,0.79,0.55
                                    C20.71,21.38,24,17.08,24,12C24,5.65,18.35,0.5,12,0.5z"/>
                                </svg>
                            ''')

                        with ui.link(target='https://t.me/tigrstvoegodvora'):
                            ui.html('''
                                <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6 text-white hover:text-coral transition"
                                     viewBox="0 0 240 240" fill="currentColor">
                                  <path d="M120,0C53.7,0,0,53.7,0,120s53.7,120,120,120s120-53.7,120-120S186.3,0,120,0z M177.5,77.3
                                    l-20.2,95.2c-1.5,6.6-5.5,8.3-11.1,5.2l-30.7-22.6l-14.8,14.3c-1.6,1.6-2.9,2.9-5.8,2.9l2.1-29.6l53.9-48.7
                                    c2.3-2.1-0.5-3.2-3.5-1.2l-66.6,42l-28.7-9c-6.2-1.9-6.4-6.2,1.3-9.1l111.9-43.2C174.4,64.4,179.6,67.8,177.5,77.3z"/>
                                </svg>
                            ''')

                        with ui.link(target='https://vk.com/renatayupov'):
                            ui.html('''
                            <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6 text-white hover:text-coral transition 
                            x="0px" y="0px" viewBox="0 0 50 50" fill="currentColor">
    <path d="M41,4H9C6.24,4,4,6.24,4,9v32c0,2.76,2.24,5,5,5h32c2.76,0,5-2.24,5-5V9C46,6.24,43.76,4,41,4z M37.72,33l-3.73-0.01 c0,0-0.08,0.01-0.21,0.01c-0.3,0-0.92-0.08-1.65-0.58c-1.31-0.91-2.56-3.17-3.55-3.17c-0.07,0-0.13,0.01-0.19,0.03 c-0.86,0.27-1.12,1.13-1.12,2.18c0,0.37-0.26,0.54-0.96,0.54h-1.93c-2.16,0-4.25-0.05-6.6-2.62c-3.46-3.79-6.7-10.53-6.7-10.53 s-0.18-0.39,0.01-0.62c0.18-0.21,0.6-0.23,0.76-0.23c0.04,0,0.06,0,0.06,0h4c0,0,0.37,0.07,0.64,0.27c0.23,0.17,0.35,0.48,0.35,0.48 s0.68,1.32,1.53,2.81c1.43,2.46,2.2,3.28,2.75,3.28c0.09,0,0.18-0.02,0.27-0.07c0.82-0.45,0.58-4.09,0.58-4.09s0.01-1.32-0.42-1.9 c-0.33-0.46-0.96-0.59-1.24-0.63c-0.22-0.03,0.14-0.55,0.62-0.79c0.62-0.3,1.65-0.36,2.89-0.36h0.6c1.17,0.02,1.2,0.14,1.66,0.25 c1.38,0.33,0.91,1.62,0.91,4.71c0,0.99-0.18,2.38,0.53,2.85c0.05,0.03,0.12,0.05,0.21,0.05c0.46,0,1.45-0.59,3.03-3.26 c0.88-1.52,1.56-3.03,1.56-3.03s0.15-0.27,0.38-0.41c0.22-0.13,0.22-0.13,0.51-0.13h0.03c0.32,0,3.5-0.03,4.2-0.03h0.08 c0.67,0,1.28,0.01,1.39,0.42c0.16,0.62-0.49,1.73-2.2,4.03c-2.82,3.77-3.14,3.49-0.8,5.67c2.24,2.08,2.7,3.09,2.78,3.22 C39.68,32.88,37.72,33,37.72,33z"></path>
</svg>
                            ''')

            # Разделитель
            ui.separator().classes('bg-medium-blue')

            # Копирайт
            ui.label('Дизайн и разработка - Ренат').classes('text-center text-sm opacity-50')
