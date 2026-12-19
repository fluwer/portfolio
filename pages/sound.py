from nicegui import ui

from components.link import link
from components.section import section, section_head
from data import contacts
from data.tracks import TRACKS

PLAYER = ('https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/tracks/{id}'
          '&color=%23f2775d&auto_play=false&hide_related=true&show_comments=false'
          '&show_user=true&show_reposts=false&show_teaser=false&visual=true')


def content():
    with section('sound'):
        with section_head('Саунд-дизайн', 'Музыка для игр', 'Ещё я иногда пишу музыку.'):
            with link(contacts.SOUNDCLOUD, 'btn btn-ghost', new_tab=True):
                ui.label('Все треки на SoundCloud')
                ui.icon('north_east')
        with ui.element('div').classes('tracks'):
            for track_id, title in TRACKS:
                ui.html(f'<iframe title="Fluwer, {title}" loading="lazy" allow="autoplay" '
                        f'src="{PLAYER.format(id=track_id)}"></iframe>').classes('track glass reveal')
