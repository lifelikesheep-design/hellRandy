# Discord "kick-to-out" Bot

A slash command bot: `/kick-to-out user:@SomeUser`
- Moves the target user to a voice channel named **out**
- Removes a role from them (edit the placeholder name in `bot.py`)

## 1. Create the bot in Discord's Developer Portal
1. Go to https://discord.com/developers/applications and click **New Application**.
2. Under **Bot**, click **Add Bot**.
3. Under **Privileged Gateway Intents**, enable **Server Members Intent**.
4. Copy the **Bot Token** (Reset Token if needed) — you'll need this for `.env`.
5. Under **OAuth2 → URL Generator**:
   - Scopes: `bot`, `applications.commands`
   - Bot Permissions: `Move Members`, `Manage Roles`
   - Open the generated URL to invite the bot to your server.
6. **Important:** In your server, drag the bot's role **above** the role you want it to remove (Discord won't let a bot remove/manage roles higher than its own).

## 2. Set up the project
```bash
cd discord-bot
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and paste in your token:
```bash
cp .env.example .env
```
```
DISCORD_TOKEN=your_actual_token_here
```

## 3. Configure the bot
Open `bot.py` and edit these two lines near the top:
```python
OUT_CHANNEL_NAME = "out"                        # already matches your channel name
ROLE_TO_REMOVE_NAME = "PLACEHOLDER_ROLE_NAME"    # <-- change to your real role name
```

## 4. Run it
```bash
python bot.py
```
On first run it registers the `/kick-to-out` slash command with Discord (can take up to an hour to appear globally the very first time, usually seconds in practice — restarting the bot resyncs it instantly for testing if you scope sync to a single guild).

## 5. Use it
In any text channel, type `/kick-to-out` and select a user. Only server members with **Move Members** and **Manage Roles** permissions can run it.

## Notes / things you might want to change
- If the user isn't currently in a voice channel, the move step is skipped (you'll get a warning, not a crash).
- If the role name doesn't match exactly, you'll get a warning telling you so — double check spelling/case.
- Right now results are sent as an ephemeral (private) reply to whoever ran the command. Let me know if you'd rather it post publicly or log to a specific channel.
