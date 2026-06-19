import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# ---------------- LOGGING ----------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ---------------- BOT TOKEN ----------------
BOT_TOKEN = os.getenv("BOT_TOKEN")

print("DEBUG TOKEN:", BOT_TOKEN)

if not BOT_TOKEN:
    raise Exception("BOT_TOKEN is missing in environment variables")

# ---------------- EXAM LINK ----------------
EXAM_LINK = "https://practiceonly7.netlify.app"

# ---------------- START COMMAND ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("START COMMAND RECEIVED")

    user_name = update.effective_user.first_name

    message = f"""
👋 ሰላም {user_name}!

እንኳን ወደ Practice Only በደህና መጡ።

📝 ፈተናውን ለመጀመር:

{EXAM_LINK}

🚀 መልካም ዕድል!
"""

    await update.message.reply_text(message)
# ---------------- HELP COMMAND ----------------
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"📝 ፈተናውን ለመጀመር:\n{EXAM_LINK}"
    )

# ---------------- MAIN ----------------
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("✅ Bot Started Successfully")

    app.run_polling(drop_pending_updates=True)

# ---------------- RUN BOT ----------------
if __name__ == "__main__":
    main()