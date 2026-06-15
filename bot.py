#!/usr/bin/env python3
# ============================================================
# BOT DE TELEGRAM — Listo para Railway
# ============================================================

import os
import logging
from datetime import datetime
import pytz
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# ──────────────────────────────────────────────
# CONFIGURACIÓN — El token se lee desde Railway
# (No pongas el token directamente aquí)
# ──────────────────────────────────────────────
TOKEN    = os.environ.get("BOT_TOKEN")
BOT_NAME = os.environ.get("BOT_NAME", "Mi Bot")

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


# ──────────────────────────────────────────────
# COMANDOS
# ──────────────────────────────────────────────

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    nombre = update.effective_user.first_name or "usuario"
    await update.message.reply_text(
        f"👋 ¡Hola, {nombre}! Soy *{BOT_NAME}*.\n\n"
        f"/ayuda — Ver todos los comandos\n"
        f"/info — Información del bot\n"
        f"/ping — Verificar conexión\n"
        f"/hora — Ver la hora actual",
        parse_mode="Markdown",
    )

async def cmd_ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"📋 *Comandos disponibles:*\n\n"
        f"/start — Bienvenida\n"
        f"/ayuda — Esta lista\n"
        f"/info — Info del bot\n"
        f"/ping — Verificar conexión\n"
        f"/hora — Hora actual en Lima",
        parse_mode="Markdown",
    )

async def cmd_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"ℹ️ *Información:*\n\n"
        f"• Bot: *{BOT_NAME}*\n"
        f"• Versión: 1.0.0\n"
        f"• Servidor: Railway ☁️\n"
        f"• Tu ID: `{update.effective_user.id}`",
        parse_mode="Markdown",
    )

async def cmd_ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🏓 Pong! Estoy activo.")

async def cmd_hora(update: Update, context: ContextTypes.DEFAULT_TYPE):
    zona = pytz.timezone("America/Lima")
    ahora = datetime.now(zona).strftime("%A, %d de %B de %Y — %H:%M:%S")
    await update.message.reply_text(f"🕐 {ahora}")

async def texto_libre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.lower()
    if "hola" in texto or "buenas" in texto:
        await update.message.reply_text("👋 ¡Hola! Usa /ayuda para ver mis comandos.")
    elif "gracias" in texto:
        await update.message.reply_text("😊 ¡De nada!")
    else:
        await update.message.reply_text("No entendí eso. Prueba con /ayuda.")


# ──────────────────────────────────────────────
# ARRANQUE
# ──────────────────────────────────────────────

def main():
    if not TOKEN:
        logger.error("❌ No se encontró BOT_TOKEN en las variables de entorno.")
        return

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("ayuda", cmd_ayuda))
    app.add_handler(CommandHandler("help",  cmd_ayuda))
    app.add_handler(CommandHandler("info",  cmd_info))
    app.add_handler(CommandHandler("ping",  cmd_ping))
    app.add_handler(CommandHandler("hora",  cmd_hora))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, texto_libre))

    logger.info(f"🤖 {BOT_NAME} corriendo en Railway...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
