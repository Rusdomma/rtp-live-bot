from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "INSERISCI_IL_TOKEN_DEL_TUO_BOT"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎰 Bot RTP Live Casinò\n\n"
        "Comandi disponibili:\n"
        "/rtp - mostra RTP giochi\n"
    )

async def rtp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    messaggio = (
        "📊 RTP giochi:\n\n"
        "🎲 Roulette europea: 97,30%\n"
        "🃏 Blackjack: circa 99,50%\n"
        "🟡 Baccarat: circa 98,94%\n"
    )
    await update.message.reply_text(messaggio)

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("rtp", rtp))

app.run_polling()
