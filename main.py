import asyncio, os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
tasks = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Ami tomar Assistant Manager!\n\n/add kaj - Notun kaj\n/today - Ajker kaj\n/done 1 - Kaj sesh\n/clear - Sob muche felo")

async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Evabe likho: /add Bikal 5 tay client ke call")
        return
    task = " ".join(context.args)
    tasks.append(task)
    await update.message.reply_text(f"✅ Add hoye gese: {task}")

async def today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not tasks:
        await update.message.reply_text("Ajke kono kaj nai.")
        return
    text = "📋 Ajker Kaj:\n\n"
    for i, t in enumerate(tasks, 1):
        text += f"{i}. {t}\n"
    await update.message.reply_text(text)

async def done(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        num = int(context.args[0]) - 1
        removed = tasks.pop(num)
        await update.message.reply_text(f"🎉 Sesh! {removed}")
    except:
        await update.message.reply_text("Number vul hoise.")

async def clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tasks.clear()
    await update.message.reply_text("Sob muche felsi.")

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(CommandHandler("today", today))
    app.add_handler(CommandHandler("done", done))
    app.add_handler(CommandHandler("clear", clear))
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
