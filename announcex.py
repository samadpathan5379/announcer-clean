import os
from threading import Thread
from flask import Flask
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
PORT = int(os.getenv("PORT", 10000))

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN missing")

# --- Flask (required for Render free) ---
app = Flask(__name__)

@app.route("/")
def home():
    return "AnnounceX alive"

def run_web():
    app.run(host="0.0.0.0", port=PORT)

Thread(target=run_web, daemon=True).start()

# --- Discord bot ---
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="l!",
    intents=intents,
    help_command=None
)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="server announcements"
        )
    )

@bot.command()
@commands.has_permissions(administrator=True)
async def announce(ctx, channel: discord.TextChannel, *, message: str):
    embed = discord.Embed(
        title="📢 Announcement",
        description=message,
        color=0x2ECC71
    )
    embed.set_footer(text="— AnnounceX")
    await channel.send(embed=embed)
    await ctx.message.add_reaction("✅")

bot.run(TOKEN)
