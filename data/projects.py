from textwrap import dedent

from schemas.project import Category, ProjectLink, ProjectSchema
from utils.images import project_images


def md(text: str) -> str:
    return dedent(text).strip()


def video(url: str) -> ProjectLink:
    return ProjectLink(label='Видео', url=url, icon='play_circle')


def source(url: str, label: str = 'Исходники') -> ProjectLink:
    return ProjectLink(label=label, url=url, icon='code')


def download(url: str, label: str = 'Скачать') -> ProjectLink:
    return ProjectLink(label=label, url=url, icon='download')


def site(url: str, label: str = 'Открыть сайт') -> ProjectLink:
    return ProjectLink(label=label, url=url, icon='open_in_new')


def bot(url: str) -> ProjectLink:
    return ProjectLink(label='Открыть бота', url=url, icon='smart_toy')


# Описание проекта: 1–2 предложения «что это» и блок «Что я сделал» на 3–5 пунктов.
projects = [
    ProjectSchema(
        slug='aiot',
        title='AIoT Platform',
        category=Category.WEB_APPS,
        summary='ML-платформа СПбГУ. В команде бэкенда делал датасеты, разметку и проверку качества данных.',
        description=md('''
            ML-платформа Центра ИИ СПбГУ: датасеты, разметка, обучение моделей и запуск их на серверах
            и edge-устройствах. Работал в команде бэкенда центрального сервиса.

            ##### Что я сделал
            - Датасеты с версиями: загрузка архивов в MinIO, распаковка, предпросмотр
            - Интеграцию с Label Studio: сессии разметки, вебхуки прогресса, экспорт размеченных данных
              обратно в датасет
            - Проверку качества датасета на pandas с итоговым баллом
            - Журнал действий пользователей и приватные шаблоны пайплайнов
            - Единую пагинацию и документацию API, миграции и unit-тесты
        '''),
        technologies=['Python', 'FastAPI', 'PostgreSQL', 'SQLAlchemy', 'Alembic', 'Celery', 'Redis', 'MinIO S3',
                      'Keycloak', 'Label Studio', 'pandas', 'pytest', 'Docker'],
        images=project_images('aiot'),
        links=[site('https://aiot.platform.ai-center.online/')],
    ),
    ProjectSchema(
        slug='income-crm-v2',
        title='IncomeCRM v2',
        category=Category.WEB_APPS,
        summary='CRM для компании инженерных систем: воронка, склад с QR-кодами, сметы. Сделал целиком.',
        description=md('''
            Вторая версия CRM для компании, которая проектирует и монтирует инженерные системы:
            микросервисы и отдельный фронтенд на Vue. Сделал проект целиком.

            ##### Что я сделал
            - Микросервисный бэкенд на FastAPI с ролевым доступом и FastStream
            - Фронтенд на Vue 3 и TypeScript
            - Воронку проектов, склад с QR-кодами, учёт денег, аналитику и календарь монтажников
            - Сметы с выгрузкой в PDF и Excel, парсер каталогов поставщиков
            - Интеграции с GreenSMS, Марквизом и сайтом incomei.ru, деплой в Docker за nginx
        '''),
        technologies=['Python', 'FastAPI', 'SQLAlchemy', 'Alembic', 'Redis', 'FastStream', 'AWS S3',
                      'DI', 'Granian', 'Docker', 'Vue 3', 'TypeScript', 'Vite', 'nginx'],
        images=project_images('income-crm-v2'),
        links=[site('https://incomecrm.ru/')],
    ),
    ProjectSchema(
        slug='income-crm',
        title='IncomeCRM',
        category=Category.WEB_APPS,
        summary='Первая версия CRM: бэкенд на FastAPI и интерфейс на NiceGUI. Сделал целиком.',
        description=md('''
            Первая версия CRM для той же компании. Сделал целиком.

            ##### Что я сделал
            - Бэкенд на FastAPI с ролевым доступом
            - Интерфейс на NiceGUI
            - Воронку проектов, учёт инвентаря, клиентов, поступлений и сотрудников
            - Деплой в Docker
        '''),
        technologies=['Python', 'FastAPI', 'NiceGUI', 'SQLAlchemy', 'Alembic', 'Redis', 'FastStream', 'AWS S3',
                      'DI', 'Gunicorn', 'Docker', 'HTML', 'CSS'],
        images=project_images('income-crm'),
    ),
    ProjectSchema(
        slug='studgen',
        title='Studgen',
        category=Category.WEB_APPS,
        summary='Сервис генерации студенческих работ нейросетью с выгрузкой в PDF и Word.',
        description=md('''
            Сервис, который пишет студенческие работы и материалы для подготовки к экзаменам с помощью
            нейросети и отдаёт готовые документы.

            ##### Что я сделал
            - Бэкенд на FastAPI со слоями API, сервисов и данных
            - Авторизацию по JWT и роли
            - Очередь генерации на Redis и APScheduler, чтобы долгие задачи не держали API
            - Сборку документов PDF и Word и хранение в MinIO
        '''),
        technologies=['Python', 'FastAPI', 'PostgreSQL', 'MinIO S3', 'Redis', 'APScheduler', 'asyncio'],
        images=project_images('studgen'),
        links=[site('https://studgen.ru/')],
    ),
    ProjectSchema(
        slug='connectia',
        title='Connectia',
        category=Category.BOTS,
        summary='Мой стартап: Telegram-бот для знакомств с анкетами, анонимным чатом и проверкой по видео.',
        description=md('''
            Telegram-бот для знакомств: анкеты со свайпами, анонимный чат с подсказками тем, мини-игры.
            Контакты показываются только с согласия пользователя. Мой собственный стартап, продвигаю
            через Яндекс Директ.

            ##### Что я сделал
            - Бота на Aiogram целиком: анкеты, фильтры, подбор собеседника в реальном времени
            - Проверку профиля по видеокружку с распознаванием лица на OpenCV
            - Оплату через ЮKassa и Telegram Payments
            - Фоновые задачи на Celery, очистку истории чатов через Redis, деплой в Docker
        '''),
        technologies=['Python', 'Aiogram', 'PostgreSQL', 'SQLAlchemy', 'Alembic', 'OpenCV', 'AWS', 'Redis',
                      'Celery', 'Docker', 'Telegram Payments', 'ЮKassa'],
        images=project_images('connectia'),
        links=[bot('https://t.me/ConnectiaChatBot')],
    ),
    ProjectSchema(
        slug='neuralean',
        title='Neuralean AI',
        category=Category.BOTS,
        summary='Бот на заказ: определяет эмоции по тексту, голосу и видео, записывает к психологу.',
        description=md('''
            Telegram-бот, который определяет эмоции по тексту, голосу и видео и помогает записаться
            к психологу. Сделал под ключ на заказ через Kwork.

            ##### Что я сделал
            - Анализ эмоций на DeepFace и интеграцию с DeepSeek и HeyGen
            - Подписки и промокоды через Telegram Payments
            - Запись к психологу через Google Sheets
            - Админ-панель, статистику и уведомления
            - Локализацию на русский и английский
        '''),
        technologies=['Python', 'Aiogram', 'PostgreSQL', 'SQLAlchemy', 'Alembic', 'DeepFace', 'DeepSeek',
                      'HeyGen', 'Docker', 'Telegram Payments'],
        images=project_images('neuralean'),
        links=[bot('https://t.me/Neuralean_ai_bot')],
    ),
    ProjectSchema(
        slug='snake-tower',
        title='Snake Tower',
        category=Category.GAMES,
        summary='«Змейка» плюс tower defense: собираешь поезд из вагонов с пушками и отбиваешься от зомби.',
        description=md('''
            Гибрид «змейки» и tower defense: локомотив собирает вагоны и орудия, а орудия сами стреляют
            по зомби. Опубликована в Яндекс Играх.

            ##### Что я сделал
            - Игру на Unity целиком: геймплей, волны врагов, интерфейс, сборку под WebGL
            - Подключение Yandex Games SDK и прохождение модерации
            - Локализацию на русский, английский и турецкий
            - Glitch-эффекты интерфейса на Post Processing
        '''),
        technologies=['C#', 'Unity', 'WebGL', 'Yandex SDK', 'PostProcessing'],
        images=project_images('snake-tower'),
        links=[site('https://yandex.ru/games/app/260211?lang=ru', 'Играть в Яндекс Играх')],
    ),
    ProjectSchema(
        slug='museum-tables',
        title='Интерактивные столы',
        category=Category.PROGRAMS,
        summary='Приложения для сенсорных столов музея в Ставрополе по нацпроекту «Культура». '
                'Вся разработка на мне.',
        description=md('''
            Выставочные приложения для интерактивных столов музея в Ставрополе, нацпроект «Культура».
            В экспозиции два стола о Великой Отечественной войне. В команде ребята рисовали и придумывали
            идеи, а разработка была на мне.

            ##### Что я сделал
            - Весь код приложений на Unity под сенсорный стол
            - Бизнес-логику мини-игр внутри столов
            - Интерфейс и навигацию по материалам экспозиции
        '''),
        technologies=['C#', 'Unity', 'Unity UI', 'Photoshop'],
        images=project_images('museum-tables'),
        links=[download('https://disk.yandex.ru/d/bXT8tVTtB0YYSQ', 'Материалы')],
    ),
    ProjectSchema(
        slug='mirocorp',
        title='mirocorp',
        category=Category.WEB_APPS,
        summary='Сайт-визитка IT-компании. Делал фронтенд.',
        description=md('''
            Сайт-визитка IT-компании mirocorp. Отвечал за фронтенд.

            ##### Что я сделал
            - Вёрстку страниц на NiceGUI, HTML и CSS
            - Сборку в Docker
        '''),
        technologies=['Python', 'NiceGUI', 'HTML', 'CSS', 'Docker'],
        images=project_images('mirocorp'),
        links=[site('https://mirocorp.ru/')],
    ),
    ProjectSchema(
        slug='studgen-bot',
        title='Studgen Bot',
        category=Category.BOTS,
        summary='Telegram-бот Studgen: генерация работ прямо в мессенджере.',
        description=md('''
            Telegram-бот сервиса Studgen: те же генерации, что на сайте, но в мессенджере.

            ##### Что я сделал
            - Бота на Aiogram: сценарии заказа и генерации
            - Хранение состояний диалога в Redis
            - Деплой в Docker
        '''),
        technologies=['Python', 'Aiogram', 'Redis', 'Docker'],
        images=project_images('studgen-bot'),
        links=[bot('https://t.me/studgen_bot')],
    ),
    ProjectSchema(
        slug='fsa-parser',
        title='Парсер сертификатов ФСА',
        category=Category.PARSERS,
        summary='Собирает сертификаты на шины с сайта ФСА в CSV для импорта в Битрикс.',
        description=md('''
            Интернет-магазин обязан указывать сертификаты соответствия в карточках шин, а сайт
            [ФСА](https://pub.fsa.gov.ru/) не даёт нормального поиска. Парсер собирает их автоматически.

            ##### Что я сделал
            - Парсинг сайта на Playwright и обработку архивной выгрузки CSV на pandas
            - Склейку данных: сначала действующие сертификаты, архивные как запасной вариант
            - Выгрузку CSV для Битрикса: номер, даты, бренд, модель, типоразмер, ссылка
            - Интерфейс на NiceGUI и сборку в Docker
        '''),
        technologies=['Python', 'Playwright', 'pandas', 'requests', 'NiceGUI', 'Poetry', 'Docker'],
        images=project_images('fsa-parser'),
    ),
    ProjectSchema(
        slug='ar-finishing',
        title='AR-расчёт отделочных материалов',
        category=Category.SYSTEMS,
        summary='Магистерская ВКР: замер комнаты в AR, веб-редактор и бэкенд на FastAPI.',
        description=md('''
            Магистерская ВКР: система, которая считает расход отделочных материалов для квартиры.
            Защищена на «отлично».

            ##### Что я сделал
            - AR-приложение на Unity (AR Foundation), которое снимает геометрию комнаты камерой телефона
            - Построение поверхностей помещения через LibTessDotNet
            - Веб-редактор для просмотра помещения и подсчёта материалов
            - Микросервисный бэкенд на FastAPI с PostgreSQL и MinIO
        '''),
        technologies=['C#', 'Unity', 'AR Foundation', 'LibTessDotNet', 'TextMeshPro', 'FastAPI', 'PostgreSQL',
                      'MinIO S3'],
        images=project_images('ar-finishing'),
        links=[download('https://disk.yandex.ru/i/i-ONS9vqr3w1bg', 'Демо'),
               source('https://disk.yandex.ru/i/tldH7RQ3pcvkkg')],
    ),
    ProjectSchema(
        slug='gradcars',
        title='GradCars',
        category=Category.GAMES,
        summary='Бакалаврская ВКР в ЛЭТИ: уличные гонки на Unity DOTS, больше 1000 объектов на экране.',
        description=md('''
            Бакалаврская ВКР в ЛЭТИ: игра в жанре уличных гонок на Unity DOTS. Защищена на «отлично».

            ##### Что я сделал
            - Игру на ECS-архитектуре Unity DOTS
            - Оптимизацию под массовые сцены: больше 1000 сущностей на экране одновременно
            - Гараж с выбором машины и её характеристиками
            - Проектирование системы (UML-диаграммы)
        '''),
        technologies=['C#', 'Unity', 'DOTS', 'ECS', 'PC'],
        images=project_images('gradcars'),
        links=[video('https://www.youtube.com/watch?v=KmMZkLfRcT4'),
               source('https://disk.yandex.ru/i/JAU9V_MHD9ESRg')],
    ),
    ProjectSchema(
        slug='unicum',
        title='Unicum',
        category=Category.GAMES,
        summary='Шутер от первого лица для ПК: волны монстров, боссы, герои со своими перками.',
        description=md('''
            Шутер от первого лица для ПК: волны монстров, боссы, несколько героев со своими перками
            и оружием.

            ##### Что я сделал
            - Игру на Unity целиком: стрельбу, поведение монстров и боссов, систему перков
            - Интерфейс на Unity UI с графикой из Photoshop
        '''),
        technologies=['C#', 'Unity', 'Unity UI', 'Photoshop', 'PC'],
        images=project_images('unicum'),
        links=[video('https://www.youtube.com/watch?v=VmRp4Yg9Gxc'),
               source('https://disk.yandex.ru/d/zxuCMhUhVg7VSg')],
    ),
    ProjectSchema(
        slug='ps-control',
        title='PS Control',
        category=Category.PROGRAMS,
        summary='Три программы на заказ для FunMarket: учёт PlayStation 5 и редактор квестов.',
        description=md('''
            Набор программ на заказ для развлекательного центра FunMarket.

            ##### Что я сделал
            - PS Control: учёт времени игры на PlayStation 5 для администратора
            - QuestBuilder: редактор квестов из шагов с видео, фото и настройкой звука
            - QuestStarter: запуск квеста из XML-файла
        '''),
        technologies=['C#', 'Unity', 'TextMeshPro', 'Photoshop'],
        images=project_images('ps-control'),
        links=[download('https://disk.yandex.ru/d/jO_guDgBeCZgXA')],
    ),
    ProjectSchema(
        slug='dss',
        title='СППР',
        category=Category.SYSTEMS,
        summary='Помогает выбрать лучшую альтернативу по нескольким критериям методами теории решений.',
        description=md('''
            Веб-приложение для выбора лучшей альтернативы по нескольким критериям в условиях
            неопределённости.

            ##### Что я сделал
            - Приложение на NiceGUI: ввод таблицы альтернатив и критериев, выбор метода, расчёт
              и рекомендацию
            - Реализацию классических критериев теории решений
        '''),
        technologies=['Python', 'NiceGUI', 'HTML', 'CSS'],
        images=project_images('dss'),
        links=[source('https://github.com/fluwer/SPPR', 'GitHub')],
    ),
    ProjectSchema(
        slug='fastapi-template',
        title='Шаблон FastAPI',
        category=Category.WEB_APPS,
        summary='Мой шаблон для старта проектов на FastAPI.',
        description=md('''
            Шаблон для быстрого старта проектов на FastAPI: готовая структура сервисов, DI, PostgreSQL,
            Redis, MinIO и Docker.
        '''),
        technologies=['Python', 'FastAPI', 'PostgreSQL', 'MinIO S3', 'Redis', 'APScheduler', 'asyncio', 'Docker',
                      'DI'],
        images=project_images('fastapi-template'),
        links=[source('https://github.com/fluwer/fast-api-template', 'GitHub')],
    ),
]
