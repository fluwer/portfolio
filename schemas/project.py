from enum import Enum

from pydantic import BaseModel


class Category(str, Enum):
    GAMES = 'Игры'
    WEB_APPS = 'Веб-приложения'
    BOTS = 'Боты'
    PROGRAMS = 'Софт'
    SYSTEMS = 'Системы'
    PARSERS = 'Парсеры'


class ProjectLink(BaseModel):
    label: str
    url: str
    icon: str = 'open_in_new'


class ProjectSchema(BaseModel):
    slug: str
    title: str
    category: Category
    year: int | None = None
    summary: str
    description: str
    technologies: list[str]
    images: list[str]
    links: list[ProjectLink] = []
