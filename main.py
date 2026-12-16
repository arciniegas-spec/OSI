import discord
from discord.ext import commands
from settings import settings
from bot_logic import *

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'Bot conectado: {bot.user}')


@bot.command()
async def hello(ctx):
    await ctx.send('¡Hola! Soy un bot')


@bot.command()
async def smile(ctx):
    await ctx.send(gen_emodji())


@bot.command()
async def coin(ctx):
    await ctx.send(flip_coin())


@bot.command()
async def passw(ctx):
    await ctx.send(gen_pass(10))


@bot.command()
async def help(ctx):
    await ctx.send(
        "**🤖 COMANDOS DEL BOT**\n"
        "`$hello` - Saluda.\n"
        "`$smile` - Envía un emoji aleatorio.\n"
        "`$coin` - Lanza una moneda.\n"
        "`$passw` - Genera una contraseña.\n"
        "`$help` - Muestra todos los comandos."
    )


bot.run(settings["TOKEN"])
