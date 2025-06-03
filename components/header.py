from nicegui import ui


def create_header():
    with ui.row().classes(
            'header-animate flex justify-between items-center w-full bg-dark shadow-lg '
            'px-6 py-4 fixed top-0 left-0 right-0 z-50'
    ):
        with ui.row().classes('items-center gap-4'):
            ui.image('assets/images/logo.png').classes(
                'w-14 rounded-full left-2 animate-spin [animation-duration:5s]'
            )
            ui.label('Портфолио - Аюпов Ренат Наильевич').classes(
                'text-3xl font-semibold text-white'
            )

        with ui.row().classes('gap-8 mr-6'):
            for name, href in (
                    ('Главная', '#home'),
                    ('Проекты', '#projects'),
                    ('Навыки', '#skills'),
                    ('Контакты', '#contact'),
            ):
                ui.link(name, href).classes(
                    'text-lg font-medium no-underline text-white hover:text-coral '
                    'transition-colors duration-300'
                ).props('prevent_default')

    ui.add_head_html("""
      <style>
        .header-animate {
          animation: pulse 3s ease-in-out infinite;
        }
        @keyframes pulse {
          0%, 100% { box-shadow: 0 0 10px rgba(252,127,125,0.6); }
          50%      { box-shadow: 0 0 20px rgba(252,127,125,1); }
        }
      </style>
    """)

    ui.add_body_html("""
      <script>
        document.addEventListener('DOMContentLoaded', function() {
          const sectionIds = ['home', 'projects', 'skills', 'contact'];
          const offset = 300;
          const links = sectionIds.map(id => document.querySelector(`a[href="#${id}"]`));

          function updateOnScroll() {
            let active = sectionIds[0];
            for (const id of sectionIds) {
              const el = document.getElementById(id);
              if (el && el.getBoundingClientRect().top <= offset) {
                active = id;
              }
            }
            links.forEach((link, idx) => {
              if (!link) return;
              if (sectionIds[idx] === active) {
                link.classList.add('border-b-2', 'border-coral');
              } else {
                link.classList.remove('border-b-2', 'border-coral');
              }
            });
          }

          window.addEventListener('scroll', updateOnScroll);
          updateOnScroll();
        });
      </script>
    """)
