from textwrap import dedent
from typing import Optional

from pydantic import BaseModel
from enum import Enum


class Category(str, Enum):
    ALL = "Все"
    GAMES = "Игры"
    WEB_APPS = "Веб-приложения"
    BOTS = "Боты"
    PROGRAMS = "Софт"
    SYSTEMS = "Системы"
    PARSERS = "Парсеры"


class ProjectSchema(BaseModel):
    title: str
    category: Category
    description: str
    technologies: str
    images: list[str]
    demo_url: Optional[str] = None
    source_url: Optional[str] = None


projects = [
    ProjectSchema(title="Интерактивные столы",
                  category=Category.PROGRAMS,
                  description=
                  """
                  Выставочные проекты под интерактивные столы для музея в г. Ставрополь, 
                  при поддержке национального проекта "Культура", правительства Ставропольского края и администрации 
                  города Ставрополя. На данный момент публично выставлены 2 стола на темы: "Великая Отечественная Война" 
                  и "Основные вехи Великой Отечественной Войны 2.0".
                  """,
                  technologies="C#, Unity, Unity UI, Photoshop",
                  images=
                  [
                      "assets/images/project3_1.jpg",
                      "assets/images/project3_2.jpg",
                      "assets/images/project3_3.jpg",
                      "assets/images/project3_4.jpg",
                      "assets/images/project3_5.jpg",
                  ],
                  demo_url="https://disk.yandex.ru/d/bXT8tVTtB0YYSQ",
                  ),
    ProjectSchema(title="Studgen — автоматизированная платформа генерации образовательного контента",
                  category=Category.WEB_APPS,
                  description=dedent(
                      """
                      <span class="highlight">Studgen</span> - Высокопроизводительная образовательная платформа, использующая генерацию контента с помощью ИИ для учебных материалов, ресурсов для подготовки к экзаменам и персонализированных учебных процессов. Система объединяет асинхронную обработку с безопасным управлением данными для предоставления масштабируемых образовательных решений.

                      ##### Основные характеристики
                      - Генерация учебного контента с помощью ИИ
                      - Аутентификация на основе JWT и ролевая система
                      - Асинхронная обработка задач с использованием apscheduler и Redis для ресурсоемких операций
                      - Хранилище Minio S3 для созданных документов

                      ##### Технические приемы
                      - Реализует многоуровневую архитектуру с четким разделением задач (API/сервисы/уровни данных)
                      - Снижает затраты на генерацию контента на 40% по сравнению с ручными методами
                      - Генерирует документы PDF и WORD
                      """),
                  technologies="Python, FastAPI, PostgreSQL, Minio S3, Redis, apscheduler, asyncio",
                  images=
                  [
                      "assets/images/project7_1.jpg",
                      "assets/images/project7_2.jpg",
                      "assets/images/project7_3.jpg",
                      "assets/images/project7_4.jpg",
                  ],
                  demo_url="https://studgen.ru/",
                  ),
    ProjectSchema(title="Connectia",
                  category=Category.BOTS,
                  description=dedent(
                      """
                      <span class="highlight">Connectia</span> — умный тг бот для безопасных знакомств и новых встреч.
                      Личный коммерческий стартап. Активно продвигается маркетинг через сторонние ресурсы по типу Яндекс Директа.
                      Позволяет не только находить собеседников в реальном времени и свайпать анкеты с возможностью фильтрации, но и сам предлагает темы для беседы, чтобы она не казалась утомительной и повседневной.
                      Выдает личные данные пользователя ТОЛЬКО при его личном согласии (как в момент регистрации анкеты, так и в переписке p2p)

                      ##### Технические приемы

                      - Очищает историю чата по завершению определенных сценариев через редис
                      - Интеграция с платежной системой Юкасса
                      - Мини-игры в чатах
                      - Фильтры поиска (анкеты и собеседники)
                      - Верификация профиля посредством записи кружочка и определением лица через openCV
                      """),
                  technologies="Python, Aiogram, Postgres, Sqlalchemy, openCV, Alembic, Aws, Redis, Docker, Celery, Telegram Payments, Юкасса",
                  images=
                  [
                      "assets/images/connectia_1.jpg",
                      "assets/images/connectia_2.jpg",
                      "assets/images/connectia_3.jpg",
                      "assets/images/connectia_4.jpg",
                      "assets/images/connectia_5.jpg",
                  ],
                  demo_url="https://t.me/ConnectiaChatBot",
                  ),
    ProjectSchema(title="Neuralean AI",
                  category=Category.BOTS,
                  description=dedent(
                      """
                      <span class="highlight">Neuralean AI</span> — научный детектор эмоций.
                      Кворк-проект для заказчицы. Позволяет проводить анализ текста/голоса/видео посредством Deepface для определения эмоций. 
                      Интегрируется с внешними нейросетями: DeepSeek и HEYGEN.
                      Дает возможность записаться на прием к психологу.

                      ##### Технические приемы

                      - Анализ текста/голоса/видео
                      - Практика с нейропсихологом посредоством ведения переписки
                      - Подписки и система промокодов (интеграция с Telegram Payments)
                      - Статистика запросов пользователя
                      - Интеграция с Google Sheets для записи на прием
                      - Админ панель и уведомления на важные события
                      - Локализация (en+ru) через translate библиотеку
                      """),
                  technologies="Python, Aiogram, Postgres, Sqlalchemy, Deepface, DeepSeek, Heygen, Alembic, Docker, Telegram Payments",
                  images=
                  [
                      "assets/images/neuralean_1.jpg",
                      "assets/images/neuralean_2.jpg",
                      "assets/images/neuralean_3.jpg",
                      "assets/images/neuralean_4.jpg",
                  ],
                  demo_url="https://t.me/Neuralean_ai_bot",
                  ),
    ProjectSchema(title="Snake Tower",
                  category=Category.GAMES,
                  description=
                  """
                      <span class="highlight">Snake Tower</span> сочетает в себе динамику культовой «змейки» и стратегию башенной защиты. Вы управляете локомотивом на клетчатом поле, а за ним тянется хвост из платформ‑вагонов. Вместо обычной еды на треке появляются механические детали и готовые орудия. При сборе детали к хвосту прицепляется новый вагон, усиливающий ваш поезд. А оружие автоматически крепится к первой свободной платформе и начинает стрелять по ближайшим зомби.
                      Враги — зомби‑миньончики — появляются за границами поля и бегут к вашему составу. Если они добегают до вашего локомотива — игра заканчивается. Постепенно вырастайте, собирайте более мощные орудия, выживайте в волнах наступающих мертвецов и создайте непобедимый смертоносный поезд!
                      
                      Игра прошла модерацию и опубликована в Яндекс Играх. Доступна по кнопке "Демо"
                      
                      ##### Технические приемы
                      
                      - Локализация на русский/английский и турецкие языки
                      - Нестандартная смесь io игр с жанром tower defence
                      - Применение Post Processing в связке с glitch эффектами на UI элементах
                  """,
                  technologies="WEB GL, С#, Unity, Yandex SDK, PostProcessing",
                  images=
                  [
                      "assets/images/snake_tower_1.jpg",
                      "assets/images/snake_tower_2.jpg",
                  ],
                  demo_url="https://yandex.ru/games/app/260211?lang=ru",
                  ),
    ProjectSchema(title="GradCars",
                  category=Category.GAMES,
                  description=
                  """
                  Видеоигра в жанре 'уличных гонок', написанная на новом перспективно развивающемся стеке Unity 
                  DOTS (DATA-ORIENTED TECHNOLOGIES STACK). Является личной выпускной квалификационной работой по 
                  специальности 'Организация и программирование вычислительных и информационных систем', 
                  г. Санкт-Петербург (государственный электротехнический университет «ЛЭТИ» им. В.И. Ульянова (
                  Ленина)). Защитил работу по данному проекту на 'Отлично'. 
                  """,
                  technologies="PC, С#, Unity, DOTS, ECS",
                  images=
                  [
                      "assets/images/project2_1.jpg",
                      "assets/images/project2_2.jpg",
                  ],
                  demo_url="https://www.youtube.com/watch?v=KmMZkLfRcT4&ab_channel=EvilGenius",
                  source_url="https://disk.yandex.ru/i/JAU9V_MHD9ESRg",
                  ),
    ProjectSchema(title="Unicum",
                  category=Category.GAMES,
                  description=
                  """
                  Игра в жанре шутера от первого лица, для персональных компьютеров.
                  Толпы монстров, безудержное веселье, различные уникальные перки для каждого типа героя,
                  боссы и множество типов оружий.
                  """,
                  technologies="PC, С#, Unity, Unity UI, Photoshop",
                  images=
                  [
                      "assets/images/project1_1.jpg",
                      "assets/images/project1_2.jpg",
                      "assets/images/project1_3.jpg",
                      "assets/images/project1_4.png",
                  ],
                  demo_url="https://www.youtube.com/watch?v=VmRp4Yg9Gxc&ab_channel=EvilGenius",
                  source_url="https://disk.yandex.ru/d/zxuCMhUhVg7VSg",
                  ),
    ProjectSchema(title="Парсер для поиска информации на сайте pub.fsa.gov.ru",
                  category=Category.PARSERS,
                  description=dedent(
                      """
                      Веб-парсер, предназначенный для автоматического поиска и извлечения информации о сертификатах соответствия на автомобильные шины с сайта https://pub.fsa.gov.ru/.

                      Задача проекта — автоматизировать процесс получения сведений о сертификатах на продукцию (в частности, пневматические шины для легковых автомобилей), которые интернет-магазин обязан указывать на карточке товара в соответствии с законодательными требованиями.

                      Сайт не предоставляет удобного механизма поиска, а также содержит как актуальные, так и архивные данные без четкой структуры. В связи с этим реализован подход, включающий:

                      - прямой парсинг веб-интерфейса с использованием Playwright;
                      - обработку выгрузки архива в формате .csv, доступного на сайте, с фильтрацией и очисткой данных;
                      - постобработку и объединение данных по признакам актуальности и уникальности;
                      - приоритетную выборку действующих сертификатов, при их отсутствии — архивных;
                      - формирование итоговой таблицы с ключевыми характеристиками продукции и прямыми ссылками на сертификаты на сайте ФСА.

                      Выходной формат — .csv, пригодный для загрузки в CMS (в частности, Битрикс), содержащий:

                      - Номер сертификата
                      - Дата выдачи и окончания действия
                      - Наименование продукции
                      - Категория (летняя/зимняя/ошипованная и т.п.)
                      - Бренд, модель, типоразмер и индексы шин
                      - Прямая ссылка на сертификат

                      Проект ориентирован на повторное использование, масштабируемую фильтрацию по брендам и моделям, а также возможность гибкой настройки поиска и экспорта.
                      """),
                  technologies="Python, Nicegui, Poetry, Docker, requests, pandas, playwright",
                  images=
                  [
                      "assets/images/project10_1.jpg",
                      "assets/images/project10_2.jpg",
                      "assets/images/project10_3.jpg",
                  ],
                  ),
    ProjectSchema(title="Система для выбора и расчета расхода отделочных материалов для жилых помещений",
                  category=Category.SYSTEMS,
                  description=
                  """
                  Выпускная квалификационная работа магистра. Система состоит из трех-компонентов: мобильное приложение на
                  базе дополненной реальности для сбора данных геометрии жилого помещения; web-редактор для визуализации
                  полученных данных и составления статистики по затратам отделочных материалов; серверное приложение с микро-сервисной
                  архитектурой для хранения и передачи данных между мобильным приложением и web-редактором.
                  Защитил работу по данному проекту на "Отлично".
                  """,
                  technologies="C#, Unity, Unity AR Foundation, LibTessDotNet, TMPro, FastAPI, PostgreSQL, Minio S3",
                  images=
                  [
                      "assets/images/project4_1.jpg",
                      "assets/images/project4_2.jpg",
                      "assets/images/project4_3.jpg",
                  ],
                  demo_url="https://disk.yandex.ru/i/i-ONS9vqr3w1bg",
                  source_url="https://disk.yandex.ru/i/tldH7RQ3pcvkkg",
                  ),
    ProjectSchema(title="PS Control",
                  category=Category.PROGRAMS,
                  description=
                  """
                  Программа написанная на языке C#, позволяет оптимизировать рабочий процесс в сфере компьютерных 
                  развлечений, в частности вести учет времени за Playstation 5. Создана исключительно для системного 
                  администратора по заказу предприятия FunMarket. QuestBuilder – это редактор квестов, позволяющий 
                  настраивать и выстраивать цепочки так называемых «шагов», которые включают в себя: название, 
                  пути к видео и фото, регулирование громкости и замьютивания аудиодорожки. QuestStarter – это 
                  запускатор квестов, позволяющий выбрать интересующий квест в формате .xml, и запустить его. Программы 
                  разработаны для удобной настройки аниматору квестов, по заказу предприятия FunMarket. 
                  """,
                  technologies="C#, Unity, TMPro, Photoshop",
                  images=
                  [
                      "assets/images/project5_1.jpg",
                      "assets/images/project5_2.jpg",
                      "assets/images/project5_3.jpg",
                  ],
                  demo_url="https://disk.yandex.ru/d/jO_guDgBeCZgXA",
                  source_url="https://disk.yandex.ru/d/jO_guDgBeCZgXA",
                  ),
    ProjectSchema(title="Система Поддержки Принятия Решений (СППР) на основе классических критериев теории решений",
                  category=Category.SYSTEMS,
                  description=
                  """
                  Данный проект представляет собой веб-интерфейсную систему поддержки принятия решений (СППР), 
                  реализованную с использованием фреймворка NiceGUI. Система предоставляет пользователю возможность 
                  оценивать и сравнивать альтернативы на основе множества критериев, применяя классические методы теории 
                  принятия решений в условиях неопределённости.
                  Пользователь может задать количество альтернатив и критериев, ввести численные значения в таблицу, 
                  а затем выбрать один из доступных алгоритмов для анализа данных. После выполнения расчёта система 
                  визуализирует результаты в виде таблицы и выводит рекомендуемую альтернативу.
                  """,
                  technologies="Python, Nicegui, HTML, CSS",
                  images=
                  [
                      "assets/images/project6_1.jpg",
                      "assets/images/project6_2.jpg",
                  ],
                  source_url="https://github.com/fluwer/SPPR",
                  ),
    ProjectSchema(title="Шаблон FastAPI для проектов",
                  category=Category.WEB_APPS,
                  description=dedent(
                      """
                      Специализированный кастомный шаблон для проектов на фреймворке FastAPI с микросервисной архитектурой и возможным расширением.
                      
                      ##### На данный момент не актуален
                      """),
                  technologies="Python, FastAPI, PostgreSQL, Minio S3, Redis, apscheduler, asyncio, Docker, DI",
                  images=
                  [
                      "assets/images/project8_1.jpg",
                      "assets/images/project8_2.jpg",
                      "assets/images/project8_3.jpg",
                  ],
                  source_url="https://github.com/fluwer/fast-api-template",
                  ),
    ProjectSchema(title="Вспомогательный бот для платформы Studgen",
                  category=Category.BOTS,
                  description=dedent(
                      """
                      <span class="highlight">StudgenBot</span> - тг бот, выполняющий аналогичные функции платформы Studgen.
                      
                      Studgen - Высокопроизводительная образовательная платформа, использующая генерацию контента с помощью ИИ для учебных материалов, ресурсов для подготовки к экзаменам и персонализированных учебных процессов. Система объединяет асинхронную обработку с безопасным управлением данными для предоставления масштабируемых образовательных решений.
                      """),
                  technologies="Python, Aiogram, Redis, Docker",
                  images=
                  [
                      "assets/images/project9_1.jpg",
                      "assets/images/project9_2.jpg",
                      "assets/images/project9_3.jpg",
                      "assets/images/project9_4.jpg",
                  ],
                  demo_url="https://t.me/studgen_bot",
                  ),
    ProjectSchema(title="[FRONTEND] Сайт-визитка",
                  category=Category.WEB_APPS,
                  description=dedent(
                      """
                      <span class="highlight">mirocorp</span> - Компания разработки IT решений."""),
                  technologies="Python, Nicegui, Docker, CSS, HTML",
                  images=
                  [
                      "assets/images/project11_1.jpg",
                      "assets/images/project11_2.jpg",
                      "assets/images/project11_3.jpg",
                      "assets/images/project11_4.jpg",
                  ],
                  demo_url="https://mirocorp.ru/",
                  ),
    ProjectSchema(title="Самописная CRM система",
                  category=Category.WEB_APPS,
                  description=dedent(
                      """
                      <span class="highlight">IncomeCRM</span> - Самописная CRM система в области инженерных систем.
                      
                      Состоит из двух компонентов: backend+frontend.
                      
                      Закрытый доступ исходя из ролевой системы. Предоставляет:
                      
                      - Учет ведения проектов по воронке
                      - Управление инвентарем
                      - Удобную работу с клиентами
                      - Фиксирование денежных поступлений
                      - Управление внутренним персоналом
                      
                      Внешние интеграции:
                      
                       - Cамописный 3D редактор для разметки помещений
                       - Марквиз
                       - Официальный сайт incomei.ru (для обработки поступления заявок)
                      """),
                  technologies="Python, Nicegui, Docker, CSS, HTML, FastAPI, AWS, gunicorn, DI, "
                               "sqlalchemy, alembic, redis, greensms, faststream",
                  images=
                  [
                      "assets/images/project12_1.jpg",
                      "assets/images/project12_2.jpg",
                      "assets/images/project12_3.jpg",
                      "assets/images/project12_4.jpg",
                      "assets/images/project12_5.jpg",
                      "assets/images/project12_6.jpg",
                  ],
                  ),
]
