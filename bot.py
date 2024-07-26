from discord.ext import commands

import asyncio
import random
import itertools
import time
import discord


wav = commands.Bot(
    command_prefix='.',
    self_bot=False,
    owner_ids=[
        1248244502188265474
    ]
)

compliments = ('sissy',
    'fatass',
    'brother',
    'fat fuck',
    'gamer',
    'you meat rider',
    'dude')

recycle_e = '♻️'
gun_e = '🔫'

@wav.command()
async def rr(ctx, bullets: int =1, kick: bool = True):
    if kick:
        if ctx.channel.type !=  discord.ChannelType.group:
            return
        if ctx.channel.owner_id != wav.user.id:
            return ctx.reply('I don\'t have Owner in this groupchat, so you just have to play normally, say .rr 1 False')
    
    if bullets >= 4:
        return await ctx.reply('haha. no',
                delete_after=8,
                mention_author=False)
    chan = ctx.channel
    plrs = [ ctx.author ]
    
    
    dec = (
        'Welcome to Russian Roulette!!\n' +
        '>>> One gun, 6 chambers and {0} bullets.'.format(bullets) +
        'to join in this wonderful adventure, all you have to do is react with 🔫 *(15 secs)*\n\n' 
        '* **Our Wonderful Souls**:\n'
        f' * `@{ctx.author.name}`'
    )
    host = await ctx.reply(content=dec, mention_author=False)
    await host.add_reaction(gun_e)
    start = time.time() + 15
    
    def cc(r, u):
        print(str(r.emoji))
        print(u in plrs)
        print(r.message.id)
        print(host.id)

    while time.time() < start:
        try:
            rea, user = await wav.wait_for('reaction_add',
                timeout=1,
                check=lambda r, u: str(r.emoji) == gun_e and r.message.id == host.id and not (u in plrs) and not u.id == wav.user.id
                )
            
            plrs.append(user)
            dec = dec + f'\n * `@{user.name}`'
            await host.edit(content=dec)
            
        except asyncio.TimeoutError:
            continue
    
    await host.delete()
    
    if len(plrs) < 2:
        return await ctx.send('<@{0}> Sadly, we can\'t play russian roulette. there must be at least two players, cya!'.format(ctx.author.id))
     
    s = await ctx.send('***STARTING THE GAME*** \n\n>>> good luck to {0}\n`You guys gonna need it`'.format(','.join([ plr.name for plr in plrs ])))

    await asyncio.sleep(4)
    await s.delete()

    current_postion = 1
    chambers = [False for x in range(6)]
    souls = itertools.cycle(plrs)
    
    for _ in range(bullets):
        while True:
            n = random.randint(0, 5)
            if chambers[n]:
                continue
            chambers[n] = True
            break
    
    while bullets > 0 and len(plrs) > 1:
        print(current_postion)
        if current_postion > 6:
            current_postion = 1

        plr = next(souls)
        losers = []
        
        txt = (
            '<@{0}> guess who\'s turn it is, {1}\n'.format(plr.id, random.choice(compliments)) +
            '`You got 10 seconds to decide`\n\n' +
            '>>> ``` 🔫: Fire\n' +
            ' ♻️: Spin and Fire\n ```' 
        )
        msg = await ctx.send(txt)
        await msg.add_reaction(gun_e)
        await msg.add_reaction(recycle_e)
        
        try:
            react, user = await wav.wait_for('reaction_add',
                check = lambda r, u:
                    u == plr and str(r.emoji) in (gun_e, recycle_e) and r.message.id == msg.id,
                timeout = 10)
            
            e = str(react.emoji)
            
            if e == recycle_e:
                current_postion = random.randint(0, 5) + 1
            
            if chambers[current_postion-1]:
                await ctx.send('<@{0}>\n**BOOM** 💥🤯 and like that you were disqualified... from life of course'.format(plr.id),
                    delete_after=5)
                bullets = bullets - 1
                plrs.remove(plr)
                losers.append(plr)
                
            else:
                await ctx.send('<@{0}>\n*click* *click* hmm how are you still alive?'.format(plr.id),
                    delete_after=5)
            
        except asyncio.TimeoutError:
            await ctx.send('<@{0}>, ugh you aren\'t going? fine i\'ll do it myself.\n boom 💥 get yo ass outta here'.format(plr.id),
                    delete_after=5)
            plrs.remove(plr)
            losers.append(plr)
        
        current_postion = current_postion + 1
        await msg.delete()
        
        if kick and len(losers):
            await ctx.channel.remove_recipients(*tuple(losers))
    
    await ctx.send('CONGRATULATIONS TO:\n {0}\n You get walk free this time, play again only if you were brave enough'.format(
            '\n'.join([f'<@{x.id}>' for x in plrs])
        ))
                
    
@wav.command()
@commands.is_owner()
async def kick(ctx, *slaves: discord.User):
    if ctx.channel.type != discord.ChannelType.group or ctx.channel.owner_id != wav.user.id:
        return
    
    await ctx.channel.remove_recipients(*slaves)
    

wav.run('MTI1NzcwNTg1ODAwNDAyNTM4NA.GU6i5T.DA3zIeiEfrlPd_i_keKxfCCEFdt5A822MAfmAw')