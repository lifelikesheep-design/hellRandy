"""
Discord bot: /kick-to-out command

Slash command usage:
    /kick-to-out user:@SomeUser

What it does:
    1. Moves the target user to a voice channel named "out"
       (only works if they are currently in a voice channel).
    2. Removes a specified role from the target user.

Setup instructions are in README.md.
"""

import os
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# CONFIG — edit these two values for your server
# ---------------------------------------------------------------------------
OUT_CHANNEL_NAME = "HELL."          # name of the voice channel to move users to
ROLE_TO_REMOVE_NAME = "Saved"  # <-- change this to your real role name
# ---------------------------------------------------------------------------

TOKEN = "MTUzODA0MDcwMzAwNTc1NzUyMA.GdgupS.ipyuIpmmIcY39OIg4zh5tq9RHBpaSQTGPA1zVM"

intents = discord.Intents.default()
intents.members = True  # required to modify roles / move members

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash command(s).")
    except Exception as e:
        print(f"Failed to sync commands: {e}")
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


@bot.tree.command(name="kick-to-out", description="Move a user to the 'out' voice channel and remove their role.")
@app_commands.describe(user="The user to move and modify")
async def kick_to_out(interaction: discord.Interaction, user: discord.Member):
    guild = interaction.guild
    if guild is None:
        await interaction.response.send_message("This command can only be used in a server.", ephemeral=True)
        return

    # Permission check: require the invoker to have Move Members + Manage Roles
    perms = interaction.user.guild_permissions
    if not (perms.move_members and perms.manage_roles):
        await interaction.response.send_message(
            "You need Move Members and Manage Roles permissions to use this command.",
            ephemeral=True,
        )
        return

    await interaction.response.defer(ephemeral=True)

    results = []

    # 1. Move the user to the "out" voice channel
    out_channel = discord.utils.get(guild.voice_channels, name=OUT_CHANNEL_NAME)
    if out_channel is None:
        results.append(f"⚠️ Couldn't find a voice channel named '{OUT_CHANNEL_NAME}'.")
    elif user.voice is None or user.voice.channel is None:
        results.append(f"⚠️ {user.display_name} is not currently in a voice channel, so they weren't moved.")
    else:
        try:
            await user.move_to(out_channel)
            results.append(f"✅ Moved {user.display_name} to '{OUT_CHANNEL_NAME}'.")
        except discord.Forbidden:
            results.append("❌ I don't have permission to move that user.")
        except discord.HTTPException as e:
            results.append(f"❌ Failed to move user: {e}")

    # 2. Remove the specified role
    role = discord.utils.get(guild.roles, name=ROLE_TO_REMOVE_NAME)
    if role is None:
        results.append(f"⚠️ Couldn't find a role named '{ROLE_TO_REMOVE_NAME}'. Update ROLE_TO_REMOVE_NAME in bot.py.")
    elif role not in user.roles:
        results.append(f"⚠️ {user.display_name} doesn't have the '{ROLE_TO_REMOVE_NAME}' role.")
    else:
        try:
            await user.remove_roles(role)
            results.append(f"✅ Removed role '{ROLE_TO_REMOVE_NAME}' from {user.display_name}.")
        except discord.Forbidden:
            results.append("❌ I don't have permission to remove that role (check my role is above it).")
        except discord.HTTPException as e:
            results.append(f"❌ Failed to remove role: {e}")

    await interaction.followup.send("\n".join(results), ephemeral=True)


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("DISCORD_TOKEN not found. Set it in a .env file or environment variable.")
    bot.run(TOKEN)
