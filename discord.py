import discord
from discord.ext import commands

# ---------- CONFIG ----------
TOKEN = "MTQyOTMwMzQ5MzU0OTc1MjM5MA.GqkPW0.9yrD5gNQsB1FuQSi2Dn7WZDFZLkO4L3JD-kBdI"  # Replace with your bot token
COMMAND_PREFIX = "!"
BANNED_WORDS = ["nword", "nigga", "nigger"]  # Add more banned words
# -----------------------------

# Intents allow the bot to read messages
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)

# -----------------------------
# Events
# -----------------------------

@bot.event
async def on_ready():
    print(f"{bot.user} is online and ready!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return  # Ignore bot messages

    # Check for banned words
    if any(word.lower() in message.content.lower() for word in BANNED_WORDS):
        try:
            await message.delete()
            try:
                await message.author.send(f"⚠️ Your message in {message.channel.mention} contained a banned word and was deleted.")
            except discord.Forbidden:
                # Can't send DM
                pass
            await message.channel.send(f"{message.author.mention}, that word is not allowed!", delete_after=5)
        except discord.Forbidden:
            print("Missing permission to delete messages.")

    await bot.process_commands(message)  # Needed for commands to work

# -----------------------------
# Commands
# -----------------------------

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! 🏓")

# -----------------------------
# Run the bot
# -----------------------------
bot.run(TOKEN)
