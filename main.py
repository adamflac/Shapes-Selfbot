import requests
import io
import mimetypes
import asyncio
import os
import re
from urllib.parse import urlparse


import discord


wavy = discord.Client()

AI_CHANNEL      = 1257720769795068077
AI_ID           = 1257710778967130175
AI_LAST_CHANNEL = None

ai_msgs = {}

@wavy.event
async def on_ready():
    print('i am ready')

@wavy.event
async def on_message(msg):

        
            



def get_files_from(msg, **kwargs) -> list:
    video = kwargs.pop('video', False)
    image = kwargs.pop('image', True)
    no_tenor = kwargs.pop('no_tenor', True)
     
    urls = []
    for att in msg.attachments:
        urls.append(att.url)

    #print(msg.__dict__)
    for e in msg.embeds:
        
        if (e.type == 'video' and video) or (e.type == 'image' and image):
            urls.append(e.url)
        elif e.type == 'gifv' and image:
            urls.append(e.thumbnail.url)
    return list(filter(lambda x: 'tenor' not in x, urls)) if no_tenor else urls

def get_mime(url: str):
    m, _ = mimetypes.guess_type(url)
    if m is None:
        return None, None

    ext = mimetypes.guess_extension(m)
    return m, ext

def download_bytes(url: str) -> bytes:
    r = requests.get(url)
    b = io.BytesIO(r.content)
    b.seek(0)
    return b


wavy.run('MTI1ODQ5MjY0NjEzODMxNDg4Mw.GGoGt5.W_gUR0FFdTOXb7-vHWmHgCpzEN32KqUfb6cGBc')
