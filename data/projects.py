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


projects = [
    ProjectSchema(
        slug='aiot',
        title='AIoT Platform',
        category=Category.WEB_APPS,
        summary='ML-платформа СПбГУ: датасеты и разметка, обучение моделей, оптимизация под edge-устройства, '
                'видеоаналитика.',
        description=md('''
            Платформа для машинного обучения и работы с умными устройствами, которую разрабатывают в СПбГУ.
            На ней можно готовить и размечать датасеты, обучать ML-модели, оптимизировать их под конкретное
            железо (edge-устройства), запускать видеоаналитику и собирать пайплайны обработки данных
            из готовых блоков. Доступ разграничен по организациям и проектам через Keycloak.

            Работал в команде бэкенда над центральным сервисом платформы: FastAPI, Clean Architecture и DDD,
            фоновые задачи на Celery.

            ##### Чем занимался на проекте
            - **Датасеты с версиями**: загрузка, распаковка zip/tar-архивов в MinIO с защитой от zip-slip,
              предпросмотр и список файлов каждой версии
            - **Интеграция с Label Studio**: сессии разметки (bounding box, классификация изображений и таблиц),
              генерация конфигурации разметки, учёт прогресса через вебхуки, экспорт размеченного проекта
              обратно в датасет фоновой задачей
            - **Проверка качества датасета**: профилирование данных на pandas по полноте, уникальности,
              согласованности типов и выбросам (IQR), итоговый балл качества на карточке датасета
            - **Аудит действий пользователей**: журнал изменений в организациях, проектах и пайплайнах с API
              для просмотра; запись журнала никогда не ломает основную операцию
            - **Шаблоны пайплайнов**: приватные шаблоны организации, теги и категории, проверка доступа по правам
            - **API**: единая пагинация списков, описание ответов и ошибок в OpenAPI, доработка Swagger
            - Миграции Alembic и unit-тесты на весь новый код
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
        summary='Самописная CRM для компании в сфере инженерных систем',
        description=md('''
            Самописная CRM-система в области инженерных систем. Микросервисная архитектура.
            Закрытый доступ на основе ролевой системы.

            ##### Возможности
            - Ведение проектов по воронке
            - Управление инвентарём и складским учетом с помощью QR кодов
            - Удобная работа с клиентами и заявками
            - Фиксация денежных поступлений и расходов
            - Аналитика по проектам
            - Управление внутренним персоналом, понимание где какой монтажник задействован
            - Календарь задач с приоритетами по каждой специализации
            - Составление смет и их формирование в pdf и excel форматы
            - Парсер каталога материалов от поставщиков

            ##### Внешние интеграции
            - GREEN SMS (сброс пароля и SMS информирование)
            - Марквиз (новые заявки и лиды)
            - Официальный сайт incomei.ru (новые заявки и лиды)
        '''),
        technologies=['Python', 'FastAPI', 'SQLAlchemy', 'Alembic', 'Redis', 'FastStream', 'AWS S3',
                      'DI', 'Granian', 'Docker', 'VUE 3', 'Type Script', "Vite", 'nginx'],
        images=project_images('income-crm-v2'),
        links=[site('https://incomecrm.ru/')],
    ),
    ProjectSchema(
        slug='income-crm',
        title='IncomeCRM',
        category=Category.WEB_APPS,
        summary='Самописная CRM для компании в сфере инженерных систем',
        description=md('''
            Самописная CRM-система в области инженерных систем. Первая версия. Состоит из двух компонентов: backend и frontend.
            Закрытый доступ на основе ролевой системы.

            ##### Возможности
            - Учёт проектов по воронке
            - Управление инвентарём
            - Удобная работа с клиентами
            - Фиксация денежных поступлений
            - Управление внутренним персоналом
        '''),
        technologies=['Python', 'FastAPI', 'NiceGUI', 'SQLAlchemy', 'Alembic', 'Redis', 'FastStream', 'AWS S3',
                      'DI', 'Gunicorn', 'Docker', 'HTML', 'CSS'],
        images=project_images('income-crm'),
    ),
    ProjectSchema(
        slug='studgen',
        title='Studgen',
        category=Category.WEB_APPS,
        summary='Платформа генерации учебных материалов с помощью ИИ: конспекты, подготовка к экзаменам, PDF/Word.',
        description=md('''
            Высокопроизводительная образовательная платформа, использующая генерацию контента с помощью ИИ
            для учебных материалов, ресурсов для подготовки к экзаменам и персонализированных учебных процессов.
            Система объединяет асинхронную обработку с безопасным управлением данными.

            ##### Основные характеристики
            - Генерация учебного контента с помощью ИИ
            - Аутентификация на основе JWT и ролевая система
            - Асинхронная обработка ресурсоёмких задач с apscheduler и Redis
            - Хранилище MinIO S3 для созданных документов

            ##### Технические приёмы
            - Многоуровневая архитектура с чётким разделением слоёв (API / сервисы / данные)
            - Снижает затраты на генерацию контента на 40% по сравнению с ручными методами
            - Генерирует документы PDF и Word
        '''),
        technologies=['Python', 'FastAPI', 'PostgreSQL', 'MinIO S3', 'Redis', 'apscheduler', 'asyncio'],
        images=project_images('studgen'),
        links=[site('https://studgen.ru/')],
    ),
    ProjectSchema(
        slug='connectia',
        title='Connectia',
        category=Category.BOTS,
        summary='Telegram-бот для безопасных знакомств: анкеты, анонимный чат, мини-игры и верификация по видео.',
        description=md('''
            Умный Telegram-бот для безопасных знакомств и новых встреч. Личный коммерческий стартап,
            продвигается через сторонние ресурсы вроде Яндекс Директа.

            Позволяет находить собеседников в реальном времени и свайпать анкеты с фильтрацией, а ещё сам
            предлагает темы для беседы, чтобы она не казалась утомительной. Выдаёт личные данные пользователя
            **только** с его согласия — как при регистрации анкеты, так и в переписке p2p.

            ##### Технические приёмы
            - Очистка истории чата по завершении сценариев через Redis
            - Интеграция с платёжной системой ЮKassa
            - Мини-игры в чатах
            - Фильтры поиска анкет и собеседников
            - Верификация профиля по видеокружку с распознаванием лица через OpenCV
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
        summary='Научный детектор эмоций в Telegram: анализ текста, голоса и видео, запись к психологу.',
        description=md('''
            Научный детектор эмоций. Проект на заказ (Kwork). Анализирует текст, голос и видео с помощью
            DeepFace, интегрируется с внешними нейросетями DeepSeek и HeyGen и позволяет записаться на приём
            к психологу.

            ##### Технические приёмы
            - Анализ текста, голоса и видео
            - Практика с нейропсихологом через переписку
            - Подписки и промокоды (Telegram Payments)
            - Статистика запросов пользователя
            - Интеграция с Google Sheets для записи на приём
            - Админ-панель и уведомления о важных событиях
            - Локализация (en + ru)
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
        summary='«Змейка» встречает tower defense: собирайте поезд из вагонов-орудий и отбивайтесь от зомби.',
        description=md('''
            Сочетает динамику культовой «змейки» и стратегию башенной защиты. Вы управляете локомотивом
            на клетчатом поле, а за ним тянется хвост из платформ-вагонов. Вместо еды на треке появляются
            механические детали и готовые орудия: деталь добавляет вагон, а оружие автоматически крепится
            к первой свободной платформе и стреляет по ближайшим зомби.

            Зомби появляются за границами поля и бегут к составу — если они добегут до локомотива, игра
            окончена. Растите, собирайте более мощные орудия и выживайте в волнах мертвецов!

            Игра прошла модерацию и опубликована в Яндекс Играх.

            ##### Технические приёмы
            - Локализация на русский, английский и турецкий
            - Нестандартная смесь io-игр с жанром tower defense
            - Post Processing в связке с glitch-эффектами на UI
        '''),
        technologies=['C#', 'Unity', 'WebGL', 'Yandex SDK', 'PostProcessing'],
        images=project_images('snake-tower'),
        links=[site('https://yandex.ru/games/app/260211?lang=ru', 'Играть в Яндекс Играх')],
    ),
    ProjectSchema(
        slug='museum-tables',
        title='Интерактивные столы',
        category=Category.PROGRAMS,
        summary='Выставочные приложения для интерактивных столов музея в Ставрополе по нацпроекту «Культура».',
        description=md('''
            Выставочные проекты под интерактивные столы для музея в г. Ставрополь при поддержке
            национального проекта «Культура», правительства Ставропольского края и администрации города.

            Публично выставлены 2 стола на темы «Великая Отечественная война» и
            «Основные вехи Великой Отечественной войны 2.0».
        '''),
        technologies=['C#', 'Unity', 'Unity UI', 'Photoshop'],
        images=project_images('museum-tables'),
        links=[download('https://disk.yandex.ru/d/bXT8tVTtB0YYSQ', 'Материалы')],
    ),
    ProjectSchema(
        slug='mirocorp',
        title='mirocorp',
        category=Category.WEB_APPS,
        summary='Сайт-визитка компании, разрабатывающей IT-решения. Фронтенд на NiceGUI.',
        description=md('''
            Сайт-визитка компании **mirocorp**, разрабатывающей IT-решения. Отвечал за фронтенд.
        '''),
        technologies=['Python', 'NiceGUI', 'HTML', 'CSS', 'Docker'],
        images=project_images('mirocorp'),
        links=[site('https://mirocorp.ru/')],
    ),
    ProjectSchema(
        slug='studgen-bot',
        title='Studgen Bot',
        category=Category.BOTS,
        summary='Telegram-бот платформы Studgen: генерация учебных материалов прямо в мессенджере.',
        description=md('''
            Telegram-бот, повторяющий функции платформы Studgen.

            Studgen — образовательная платформа, использующая генерацию контента с помощью ИИ для учебных
            материалов, подготовки к экзаменам и персонализированных учебных процессов.
        '''),
        technologies=['Python', 'Aiogram', 'Redis', 'Docker'],
        images=project_images('studgen-bot'),
        links=[bot('https://t.me/studgen_bot')],
    ),
    ProjectSchema(
        slug='fsa-parser',
        title='Парсер сертификатов ФСА',
        category=Category.PARSERS,
        summary='Автоматический сбор сертификатов соответствия на шины с pub.fsa.gov.ru в CSV для Битрикса.',
        description=md('''
            Веб-парсер для автоматического поиска и извлечения информации о сертификатах соответствия
            на автомобильные шины с сайта [pub.fsa.gov.ru](https://pub.fsa.gov.ru/).

            Задача — автоматизировать получение сведений о сертификатах, которые интернет-магазин обязан
            указывать на карточке товара. Сайт не даёт удобного поиска и смешивает актуальные и архивные
            данные без чёткой структуры, поэтому подход такой:

            - прямой парсинг веб-интерфейса с Playwright;
            - обработка выгрузки архива .csv с фильтрацией и очисткой данных;
            - объединение данных по признакам актуальности и уникальности;
            - приоритет действующих сертификатов, при их отсутствии — архивных;
            - итоговая таблица с характеристиками продукции и прямыми ссылками на сертификаты.

            ##### Выходной CSV (для загрузки в Битрикс)
            - Номер сертификата, даты выдачи и окончания
            - Наименование и категория продукции (летняя / зимняя / ошипованная)
            - Бренд, модель, типоразмер и индексы шин
            - Прямая ссылка на сертификат

            Проект рассчитан на повторное использование, фильтрацию по брендам и моделям и гибкую настройку
            поиска и экспорта.
        '''),
        technologies=['Python', 'Playwright', 'pandas', 'requests', 'NiceGUI', 'Poetry', 'Docker'],
        images=project_images('fsa-parser'),
    ),
    ProjectSchema(
        slug='ar-finishing',
        title='AR-расчёт отделочных материалов',
        category=Category.SYSTEMS,
        summary='Магистерская ВКР: AR-приложение для замера помещений, веб-редактор и микросервисный бэкенд.',
        description=md('''
            Система выбора и расчёта расхода отделочных материалов для жилых помещений.
            Выпускная квалификационная работа магистра, защищена на «отлично».

            ##### Три компонента
            - Мобильное приложение с дополненной реальностью для сбора геометрии помещения
            - Веб-редактор для визуализации данных и статистики затрат на материалы
            - Серверное приложение с микросервисной архитектурой для хранения и обмена данными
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
        summary='Уличные гонки на Unity DOTS. Бакалаврская ВКР в ЛЭТИ, защищена на «отлично».',
        description=md('''
            Видеоигра в жанре уличных гонок на перспективном стеке Unity DOTS
            (Data-Oriented Technology Stack).

            Выпускная квалификационная работа по специальности «Организация и программирование
            вычислительных и информационных систем», СПбГЭТУ «ЛЭТИ» им. В. И. Ульянова (Ленина).
            Защищена на «отлично».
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
        summary='Шутер от первого лица для ПК: толпы монстров, боссы, перки героев и арсенал оружия.',
        description=md('''
            Игра в жанре шутера от первого лица для персональных компьютеров. Толпы монстров,
            безудержное веселье, уникальные перки для каждого типа героя, боссы и множество видов оружия.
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
        summary='Учёт времени PlayStation 5 и редактор/запускатор квестов, сделано на заказ для FunMarket.',
        description=md('''
            Набор программ на C# для оптимизации работы в сфере компьютерных развлечений.
            Создан по заказу предприятия FunMarket.

            - **PS Control** — учёт времени за PlayStation 5 для системного администратора.
            - **QuestBuilder** — редактор квестов: цепочки «шагов» с названием, путями к видео и фото,
              громкостью и отключением звука.
            - **QuestStarter** — запуск выбранного квеста из файла .xml.
        '''),
        technologies=['C#', 'Unity', 'TextMeshPro', 'Photoshop'],
        images=project_images('ps-control'),
        links=[download('https://disk.yandex.ru/d/jO_guDgBeCZgXA')],
    ),
    ProjectSchema(
        slug='dss',
        title='СППР',
        category=Category.SYSTEMS,
        summary='Система поддержки принятия решений по классическим критериям теории решений.',
        description=md('''
            Веб-система поддержки принятия решений (СППР) на NiceGUI. Позволяет оценивать и сравнивать
            альтернативы по множеству критериев, применяя классические методы теории принятия решений
            в условиях неопределённости.

            Пользователь задаёт количество альтернатив и критериев, заполняет таблицу и выбирает алгоритм.
            Система визуализирует результат и выводит рекомендуемую альтернативу.
        '''),
        technologies=['Python', 'NiceGUI', 'HTML', 'CSS'],
        images=project_images('dss'),
        links=[source('https://github.com/fluwer/SPPR', 'GitHub')],
    ),
    ProjectSchema(
        slug='fastapi-template',
        title='Шаблон FastAPI',
        category=Category.WEB_APPS,
        summary='Кастомный шаблон для проектов на FastAPI с микросервисной архитектурой. Архивный.',
        description=md('''
            Специализированный шаблон для проектов на FastAPI с микросервисной архитектурой
            и быстрой возможностью масштабирования.
        '''),
        technologies=['Python', 'FastAPI', 'PostgreSQL', 'MinIO S3', 'Redis', 'apscheduler', 'asyncio', 'Docker',
                      'DI'],
        images=project_images('fastapi-template'),
        links=[source('https://github.com/fluwer/fast-api-template', 'GitHub')],
    ),
]
