import discord
import requests
import pyttsx3
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

def hablar(texto):
    engine = pyttsx3.init()
    engine.setProperty('rate',150) 
    engine.setProperty('volume',1.0)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(texto)
    engine.runAndWait()

@bot.command()
async def hello(ctx):
    await ctx.send('Hello!')

def obtener_clima(ciudad):
    base_url= f"https://wttr.in/{ciudad}?format=%C+%t"
    response = requests.get(base_url)
    if response.status_code == 200:
        return response.text.strip()
    else:
        return "No se pudo obtener el clima."
    

@bot.command()
async def clima(ctx, *, ciudad):
    info= obtener_clima(ciudad)
    await ctx.send(f"El clima en {ciudad} es: {info}")
    hablar(f"El clima en {ciudad} es: {info}")



bot.run('token')
