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
assets/images/       аватар, логотип, projects/<slug>/NN.webp + manifest.json
scripts/             конвертер картинок
```

## Как добавить проект

1. Положите исходные скриншоты в `assets/images/_src/<slug>/` (папка не коммитится).
   Порядок — по имени файла, первый станет обложкой.
2. Сконвертируйте картинки в WebP с миниатюрами (нужен Pillow: `pip install pillow`):

   ```bash
   python scripts/optimize_images.py
   ```

3. Добавьте `ProjectSchema(slug='<slug>', ...)` в `data/projects.py`.
   Картинки подтянутся через `project_images('<slug>')`.
