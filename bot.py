import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]

RESPUESTAS = {
    "nqnequi": "Info de /NQNEQUI — 15k",
    "nqllave": "Info de /NQLLAVE — 15k",
    "nqbancol": "Info de /NQBANCOL — 15k",
    "nqqr": "Info de /NQQR — 15k",
    "nu": "Info de /NU — 15k",
    "anulado": "Info de /ANULADO — 15k",
    "bcnequi": "Info de /BCNEQUI — 15k",
    "bcllave": "Info de /BCLLAVE — 15k",
    "bcbanco": "Info de /BCBANCO — 15k",
    "bcqr": "Info de /BCQR — 15k",
}

async def responder_comando(update: Update, context: ContextTypes.DEFAULT_TYPE):
    comando = update.message.text.split()[0].lstrip("/").split("@")[0].lower()
    texto = RESPUESTAS.get(comando)
    if texto:
        await update.message.reply_text(texto)

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    for cmd in RESPUESTAS:
        app.add_handler(CommandHandler(cmd, responder_comando))
    app.run_polling()

if __name__ == "__main__":
    main()
