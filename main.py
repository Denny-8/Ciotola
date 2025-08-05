import discord
from discord.ext import commands
from model import Prediction
from model import Risposta

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)


@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for i in ctx.message.attachments:
            file_name = i.filename
            file_path = 'Uploads/' + file_name
            await i.save(f'Uploads/{file_name}')
            await ctx.send(file_name)
            try:
                await ctx.send(Risposta(Prediction(file_path, 'keras_model.h5', 'labels.txt')))
            except:
                await ctx.send("Qualcosa è andato storto")
    
    else:
        await ctx.send("Non è stata inserita nessuna immagine")


bot.run()