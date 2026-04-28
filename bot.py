import discord
from discord.ext import commands
import asyncio
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="?", intents=intents)

@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def ping(ctx, user: discord.Member, amount: int, *, message: str):
    if amount < 1 or amount > 15:
        await ctx.send("Choose a number between 1 and 15.")
        return

    for i in range(amount):
        await ctx.send(f"{user.mention} {message}")
        await asyncio.sleep(1)

bot.run(os.getenv("TOKEN"))
