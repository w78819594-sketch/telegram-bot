from collections import defaultdict
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, CommandHandler, filters

TOKEN = "8621759587:AAFv_BLt-1IVQeo8P8hilYcef7NwAARS4IY"

message_count = 0
user_stats = defaultdict(int)

red_keywords = ["红包","red packet","airdrop","bonus","send money"]

def ai_reply(text):
    if "你好，大哥" in text:
        return "你好！我是群助手机器人 🤖"
    if "操你妈" in text:
        return "你是傻逼吗！"
    return None


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 群自爆模式启动")


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global message_count

    top = sorted(user_stats.items(), key=lambda x: x[1], reverse=True)[:5]

    text = f"📊 今日群统计\n\n消息数: {message_count}\n\n🏆 活跃榜:\n"

    for i,(user,count) in enumerate(top,1):
        text += f"{i}. {user} - {count}条\n"

    await update.message.reply_text(text)


async def monitor(update: Update, context: ContextTypes.DEFAULT_TYPE):

    global message_count

    if not update.message or not update.message.text:
        return

    text = update.message.text
    user = update.message.from_user.first_name

    message_count += 1
    user_stats[user] += 1

    for k in red_keywords:
        if k in text.lower():
            await update.message.reply_text("🎁 红包来了！")
            break

    reply = ai_reply(text)
    if reply:
        await update.message.reply_text(reply)


def main():

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stats", stats))
    app.add_handler(MessageHandler(filters.TEXT, monitor))

    print("Bot running...")
    app.run_polling()


if __name__ == "__main__":
    main()