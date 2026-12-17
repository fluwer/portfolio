# Портфолио — Ренат Аюпов

Сайт: https://portfolio-lb38.onrender.com/

Одностраничное портфолио на [NiceGUI](https://nicegui.io): проекты с галереей и полноэкранным
просмотром (PhotoSwipe), навыки, саунд-дизайн и контакты.

## Запуск

```bash
poetry install
poetry run python main.py
```

Сайт откроется на http://localhost:8080 (порт можно задать переменной `PORT`).

## Структура

```
main.py              страница и запуск сервера
theme.py             шрифты, стили, скрипты в <head>
data/                контент: проекты, навыки, треки, контакты
schemas/project.py   модели проекта
components/          шапка, футер, карточка проекта, галерея
pages/               секции страницы
assets/css/app.css   все стили (токены цвета — в :root)
assets/js/app.js     навигация, галерея, лайтбокс, копирование
assets/js/winter.js  зимняя атмосфера: гирлянды и снег
assets/images/       аватар, favicon.svg, projects/<slug>/NN.webp + manifest.json
scripts/             конвертер картинок
Dockerfile, docker-compose.yml, Caddyfile   деплой на свой сервер
```

## Деплой на свой сервер (Windows + Docker)

Сайт работает в контейнере `app`, перед ним стоит Caddy: принимает 80/443, сам получает
и продлевает HTTPS-сертификат Let's Encrypt.

1. **Домен.** В DNS домена создайте A-запись на IP сервера.
2. **Порты.** В PowerShell от администратора откройте 80 и 443 в брандмауэре Windows:

   ```powershell
   New-NetFirewallRule -DisplayName "Portfolio HTTP/HTTPS" -Direction Inbound -Protocol TCP -LocalPort 80,443 -Action Allow
   ```

   ```powershell
   New-NetFirewallRule -DisplayName "Portfolio HTTP/3" -Direction Inbound -Protocol UDP -LocalPort 443 -Action Allow
   ```

   Если сервер за роутером, пробросьте на него порты 80 и 443.
3. **Docker Desktop.** Должен работать с Linux-контейнерами. В настройках включите
   «Start Docker Desktop when you sign in», иначе после перезагрузки сайт поднимется,
   только когда кто-то войдёт в Windows.
4. **Запуск.**

   ```powershell
   git clone https://github.com/fluwer/portfolio.git
   cd portfolio
   copy .env.example .env
   ```

   В `.env` впишите свой домен, затем:

   ```powershell
   docker compose up -d --build
   ```

5. **Обновление** после `git push`: `git pull`, затем `docker compose up -d --build`.
   Логи: `docker compose logs -f`.

Без домена (`DOMAIN=localhost`) сайт откроется на https://localhost с самоподписанным
сертификатом. Так удобно проверить сборку локально.

## Как добавить проект

### 1. Скриншоты

Создайте папку `assets/images/_src/<slug>/`, где `slug` — короткое латинское имя через дефис:

```
assets/images/_src/my-new-bot/
    01.png
    02.jpg
    03.jpg
```

- Форматы: `.jpg`, `.jpeg`, `.png`, `.webp`, размер любой.
- Порядок — по имени файла, первая картинка станет обложкой карточки. Удобно называть `01`, `02`, `03`…
- Папка `_src` не коммитится — это локальные исходники, храните её у себя.

### 2. Конвертация

Из корня проекта (нужен Pillow: `pip install pillow`):

```bash
python scripts/optimize_images.py
```

Скрипт создаст `assets/images/projects/<slug>/NN.webp` и `NN_thumb.webp` и обновит `manifest.json`.

### 3. Запись в `data/projects.py`

Добавьте проект в список `projects` — место в списке = место на сайте:

```python
ProjectSchema(
    slug='my-new-bot',                      # то же имя, что у папки
    title='My New Bot',
    category=Category.BOTS,
    summary='Одна-две строки для карточки в сетке.',
    description=md('''
        Полное описание для окна проекта. Можно использовать **markdown**.

        ##### Возможности
        - Пункт 1
        - Пункт 2
    '''),
    technologies=['Python', 'Aiogram', 'Redis'],
    images=project_images('my-new-bot'),
    links=[bot('https://t.me/my_new_bot'), source('https://github.com/fluwer/my-new-bot', 'GitHub')],
),
```

Помощники для кнопок в `links`:

| Помощник        | Кнопка по умолчанию |
|-----------------|---------------------|
| `site(url)`     | «Открыть сайт»      |
| `bot(url)`      | «Открыть бота»      |
| `video(url)`    | «Видео»             |
| `source(url)`   | «Исходники»         |
| `download(url)` | «Скачать»           |

Подпись меняется вторым аргументом: `site(url, 'Играть в Яндекс Играх')`. Первая кнопка — коралловая,
остальные — прозрачные. Если ссылок нет, `links` можно не указывать.

Новая категория — допишите её в `Category` в `schemas/project.py`, фильтр подхватит сам.

### 4. Проверка и публикация

```bash
python main.py
```

Откройте http://localhost:8080, проверьте карточку, затем:

```bash
git add assets/images/projects assets/images/manifest.json data/projects.py
git commit -m "Add My New Bot project"
git push
```

### Важно

- **Скрипт пересобирает все проекты из `_src`.** Не удаляйте оттуда старые папки: проект без папки
  пропадёт из `manifest.json`, и сайт при запуске упадёт с ошибкой «Нет картинок для проекта».
- **Убрали картинку из `_src`** — удалите и её `.webp` из `assets/images/projects/<slug>/`,
  лишние файлы скрипт не чистит.
- **Живые фото блока «Обо мне»** лежат в `_src/about/` и собираются тем же скриптом;
  подписи к ним задаются в `CAPTIONS` в `data/about.py`.
- **Меняете аватар** (`_src/avatar.jpg`) — кадр задан вручную в `AVATAR_BOX`
  в `scripts/optimize_images.py`; для нового фото поправьте координаты.
