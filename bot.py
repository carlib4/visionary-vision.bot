import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8400132206:AAEWUOJjwM97Che328sgiUPtwbTb-j5Zf6o')

# Função /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Bem-vindo ao Visionary Bot!\n"
        "Use /dica para ver as categorias de dicas.\n"
        "Ou escolha diretamente um comando específico!"
    )

# Função /dica
async def dica(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 Categorias de dicas:\n"
        "1️⃣ /dicarendaextra → Renda Extra\n"
        "2️⃣ /dicaonline → Online\n"
        "3️⃣ /dicapresencial → Presenciais\n"
        "4️⃣ /dicaprodutividade → Produtividade\n"
        "5️⃣ /dicainvestimento → Investimentos\n"
        "6️⃣ /dicacriativa → Ideias Criativas\n"
        "… e muito mais! Explore os comandos!"
    )

# Função genérica para criar várias dicas numeradas
async def criar_dica(update: Update, context: ContextTypes.DEFAULT_TYPE, categoria: str, lista_dicas: list):
    msg = f"💡 Dicas de {categoria}:\n\n" + "\n".join(lista_dicas)
    await update.message.reply_text(msg)

# Exemplos de listas de dicas (preencher depois com 58 diferentes)
rendaextra = [f"{i+1}️⃣ Dica de Renda Extra #{i+1}" for i in range(10)]
online = [f"{i+1}️⃣ Dica Online #{i+1}" for i in range(10)]
presencial = [f"{i+1}️⃣ Dica Presencial #{i+1}" for i in range(10)]
produtividade = [f"{i+1}️⃣ Dica Produtividade #{i+1}" for i in range(10)]
investimento = [f"{i+1}️⃣ Dica Investimento #{i+1}" for i in range(9)]
criativa = [f"{i+1}️⃣ Dica Criativa #{i+1}" for i in range(9)]

# Funções específicas
async def dicarendaextra(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await criar_dica(update, context, "Renda Extra", rendaextra)

async def dicaonline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await criar_dica(update, context, "Online", online)

async def dicapresencial(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await criar_dica(update, context, "Presenciais", presencial)

async def dicaprodutividade(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await criar_dica(update, context, "Produtividade", produtividade)

async def dicainvestimento(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await criar_dica(update, context, "Investimentos", investimento)

async def dicacriativa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await criar_dica(update, context, "Ideias Criativas", criativa)

# Rodar o bot
app = Application.builder().token(TOKEN).build()

# Adicionando handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("dica", dica))
app.add_handler(CommandHandler("dicarendaextra", dicarendaextra))
app.add_handler(CommandHandler("dicaonline", dicaonline))
app.add_handler(CommandHandler("dicapresencial", dicapresencial))
app.add_handler(CommandHandler("dicaprodutividade", dicaprodutividade))
app.add_handler(CommandHandler("dicainvestimento", dicainvestimento))
app.add_handler(CommandHandler("dicacriativa", dicacriativa))

print("🤖 Visionary Bot rodando...")
app.run_polling()