import discord
import logging
import time
import requests


USER_AGENT = 'Mozzila/5.0'

# intents #

client = discord.Client(intents=discord.Intents.default())
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

# payloads #

def lastfm_get(payload):
    headers = {'user-agent': USER_AGENT}
    url = 'https://ws.audioscrobbler.com/2.0/'
    payload['user'] = USERNAME
    payload['api_key'] = FM_API
    payload['format'] = 'json'

    respone = requests.get(url, headers=headers, params=payload)
    return respone

def push_widget_data(track, artist, album, cover, playcount, artist_count, album_count, top_artist, top_album, weekly_scrobbles):
    url = f"https://discord.com/api/v9/applications/{APP_ID}/users/{USER_ID}/identities/0/profile"
    headers = {
        "Authorization" : f'Bot {BOT_TOKEN}',
        "Content-Type": 'application/json',
    }
    dynamic_fields = [
        {"type": 1, "name": 'now_playing', "value": f'{track}'},
        {"type": 1, "name": 'artist', 'value': f'{artist}'},
        {"type": 1, "name": 'album', 'value': f'{album}'},
        {"type": 2, "name": 'weekly_scrobbles', 'value': int(weekly_scrobbles)},
        {"type": 1, "name": 'top_artist', 'value': f'{top_artist}'},
        {"type": 1, "name": 'top_album', 'value': f'{top_album}'},
        {"type": 2, "name": 'scrobbles', 'value': int(playcount)},
        {"type": 2, "name": 'artist_scrobbles', 'value': int(artist_count)},
        {"type": 2, "name": 'album_scrobbles', 'value': int(album_count)},
    ]
    if cover:
        dynamic_fields.append({"type": 3, "name": 'cover', 'value': {"url": cover}})

    payload = {"data": {"dynamic": dynamic_fields}}
    r = requests.patch(url, headers=headers, json=payload)
    return r

# loop #

import asyncio

async def poll_lastfm():
    await client.wait_until_ready()
    last_state = None
    while not client.is_closed():
        try:
            result = get_now_playing()
            track, artist, album, cover, artist_count, album_count = result
            playcount = get_scrobble_count()
            top_artist = get_top_artist_week()
            top_album = get_top_album_week() 
            weekly_play = get_scrobble_count_week()
            current_state = (track, artist)
            if current_state != last_state:
                r = push_widget_data(track, artist, album, cover, playcount, artist_count, album_count, top_artist, top_album, weekly_play)
                print(f'{r.status_code}, {r.text}')
                last_state = current_state
        except Exception as e:
            print(f'cycle failed: {e}')
        await asyncio.sleep(30)

# on run #

@client.event
async def on_ready():
    client.loop.create_task(poll_lastfm())
    print(f'Logged in as {client.user}')

# functions #

def get_scrobble_count():
    r = lastfm_get({
        'method': 'user.getinfo'
    })
    print(f'scrobble count {r.status_code}')    
    return r.json()['user']['playcount']

def get_now_playing():
    r = lastfm_get({
        'method': 'user.getrecenttracks',
        'limit': 1
    })
    print(f'now playing {r.status_code}')
    track = r.json()['recenttracks']['track'][0]
    name = track['name']
    artist = track['artist']['#text']
    album = track['album']['#text']
    cover = track['image'][-1]['#text'] or None

    album_count = get_current_album_scrobbles(artist, album)
    artist_count = get_current_artist_scrobbles(artist)

    return name, artist, album, cover, artist_count, album_count

def get_scrobble_count_week():
    now = int(time.time())
    week_ago = now - (7*24*60*60)
    r = lastfm_get({
        'method' : 'user.getrecenttracks',
        'from': week_ago,
        'to': now,
    })
    print(f'scrobble count weekly {r.status_code}')    
    data = r.json()
    total = data['recenttracks']['@attr']['total']
    return total

def get_top_artist_week():
    r = lastfm_get({
        'method' : 'user.getweeklyartistchart',
    })
    print(f'top artist weekly {r.status_code}')    
    data = r.json()
    artist = data['weeklyartistchart']['artist'][0]
    return artist['name']

def get_top_album_week():
    r = lastfm_get({
        'method' : 'user.getweeklyalbumchart'
    })
    print(f'top album weekly {r.status_code}')    
    data = r.json()
    album = data['weeklyalbumchart']['album'][0]
    return album['name']

def get_current_album_scrobbles(artist_name, album_name):
    r = lastfm_get({
        'method' : 'album.getinfo',
        'artist' : artist_name,
        'album' : album_name,
    })
    print(f'current album scrobbles {r.status_code}')    
    data = r.json()
    return data['album']['userplaycount']

def get_current_artist_scrobbles(artist_name):
    r = lastfm_get({
        'method' : 'artist.getinfo',
        'artist' : artist_name
    })
    print(f'current artist scrobbles {r.status_code}')    
    data = r.json()
    return data['artist']['stats']['userplaycount']

client.run(BOT_TOKEN, log_handler=handler)
