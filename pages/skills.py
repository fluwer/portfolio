from nicegui import ui


def content():
    with ui.element('section').props('id=skills').classes('py-10 w-full bg-medium-blue rounded'):
        with ui.column().classes('max-w-6xl mx-auto px-6'):
            with ui.column().classes('items-center w-full'):
                ui.label('Мои навыки').classes('text-4xl font-bold text-center mb-2')

            with ui.grid(columns=2).classes('gap-6'):
                skill_category('Frontend Development', [
                    ('🌐', 'HTML'),
                    ('🎨', 'CSS'),
                    ('🗿', 'Небольшой опыт с PHP'),
                    ('🧭', 'Nicegui'),
                    ('🤖', 'Aiogram'),
                ])

                skill_category('Backend Development', [
                    ('⚡', 'FastAPI/Django'),
                    ('🐘', 'SQL | PostgreSQL/MySQL'),
                    ('🐘', 'SQLAlchemy | SQLModel'),
                    ('📦', 'AWS | MinioS3'),
                    ('⚗️', 'Alembic'),
                    ('📨', 'Postman'),
                    ('🧰', 'Redis | Redis Pub/Sub'),
                    ('🎯', 'Celery |  Rabbit MQ | kafka'),
                    ('👐', 'Websockets'),
                    ('🚦', 'Dependency Injection'),
                    ('🔨', 'Poetry/pip/uv'),
                    ('📩', 'FastStream'),
                    ('🚧', 'pytest | unittest'),
                    ('💣', 'Java | Spring Boot 3 | SDK 17 | Spring Security | Spring Data JDBC'),
                ])

                skill_category('Game Development', [
                    ('🎮', 'Unity'),
                    ('⚙️', 'DOTS'),
                    ('📦', 'ECS'),
                    ('🧠', 'Unity AR Foundation'),
                    ('📐', 'LibTessDotNet'),
                    ('💥', 'PostProcessing'),
                ])

                skill_category('DevOps / Tools', [
                    ('🐳', 'Docker | Kubernetes'),
                    ('🔧', 'Git | GitHub/GitLab'),
                    ('🔧', 'CI/CD | workflow'),
                    ('📊', 'Dozzle | Grafana'),
                    ('✏️', 'Agile | Scrum'),
                    ('🚗', 'n8n'),
                ])

                skill_category('Design / Media', [
                    ('🎨', 'Figma'),
                    ('🖼️', 'Photoshop'),
                    ('🎵', 'FL Studio'),
                ])

                skill_category('Programming Languages', [
                    ('🐍', 'Python'),
                    ('#️⃣', 'C#'),
                    ('#️⃣', 'Java'),
                ])

                skill_category('Speaking Languages', [
                    ('🇷🇺', 'Русский (родной)'),
                    ('🇬🇧', 'English (B2)'),
                ])


def skill_category(title: str, skills: list[tuple[str, str]]):
    with ui.card().classes('bg-dark-blue rounded-xl p-5 shadow-md'):
        ui.label(title).classes('text-lg font-semibold mb-2')
        with ui.row().classes('flex-wrap gap-2'):
            for icon, name in skills:
                with ui.row().classes('items-center bg-slate-800 text-white px-3 py-1 rounded-md text-sm'):
                    ui.label(icon).classes('mr-0 text-sm')
                    ui.label(name)
