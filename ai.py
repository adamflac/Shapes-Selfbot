import requests
import io
import mimetypes
import asyncio

import discord


wavy = discord.Client()

AI_CHANNEL = 1257720769795068077
AI_ID      = 1257710778967130175

ai_msgs = {}

@wavy.event
async def on_ready():
    print('i am ready')

@wavy.event
async def on_message(msg):
    if not wavy.user in msg.mentions or msg.author.id == AI_ID:
        return
    
    txt = msg.content.replace(f'<@{wavy.user.id}>', f'<@{AI_ID}>')
    cont = '{0} (aka: {1}) says:\n{2}'.format(
            to_copy.author.name,
            to_copy.author.display_name,
            txt
        )
    
    chn = wavy.get_channel(AI_CHANNEL)
    if not chn:
        chn = await wavy.fetch_channel(AI_CHANNEL)
    
    
    if msg.reference:
        ai_msg = ai_msgs.get(msg.reference.message_id)
        if (not ref) or (not ai_msg):
            return
        
        ai_sent = await ai_msg.reply(
            content = cont,
            files = [
                await f.to_file() for f in msg.attachments
            ]
        )
    else:
        ai_sent = await chn.send(
            content = cont,
            files = [
                await f.to_file() for f in msg.attachments
            ]
        )
        
    async with msg.channel.typing():
        try:
            ai_reply = await client.wait_for('message',
            timeout=15.0,
            check=lambda msg: msg.reference.message_id == ai_sent.id if msg.reference else False)
        
        except asyncio.TimeoutError:
            return await msg.add_reaction('⛔')
        
        await msg.reply(
            content = ai_reply.content,
            files = [
                await f.to_file() for f in ai_reply.attachments
            ],
            mention_author=False
        )
            
        
            



def get_files_from(msg, **kwargs) -> list:
    video = kwargs.pop('video', False)
    image = kwargs.pop('image', True)
    no_tenor = kwargs.pop('no_tenor', True)
     
    urls = []
    for att in msg.attachments:
        urls.append(att.url)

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


wavy.run('MTI1NzcwNTg1ODAwNDAyNTM4NA.GSY2s9.VCgtM4Crk6flHEyPxUJJx6e6-2hCQso9EoSLoE')
