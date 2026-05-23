import telebot
import base64

# BotFather-dan alan öz şahsy tokeniňizi şu ýere goýuň
API_TOKEN = '8825551397:AAFG3c8RnmvYIR0riKFzbMGCkuVCVW02__A'
bot = telebot.TeleBot(API_TOKEN)

# Ulanyjy /start ýazanda botuň berjek durnukly jogaby
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "👋 Salam! VLESS/VMESS kodlaryny durnukly Base64 podpiska öwürýän şahsy bota hoş geldiňiz!\n\n"
        "🚀 Maňa hemme goşjak VLESS/VMESS kodlaryňyzy bir hatda (aralaryny açyp ýa-da täze setirden) ugradyň.\n"
        "Men size Happy VPN üçin 100% durnukly Base64 koduny taýynlap bererin!"
    )
    bot.reply_to(message, welcome_text)

# Ulanyjy VLESS/VMESS kodlaryny ugradanda işläp başlaýan esasy bölüm
@bot.message_handler(func=lambda message: True)
def convert_to_base64(message):
    user_text = message.text.strip()
    
    # Eger ugradylan tekstde vless ýa-da vmess ýok bolsa, bot duýdurýar
    if "vless://" not in user_text and "vmess://" not in user_text:
        bot.reply_to(message, "⚠️ Haýyş, diňe dogry VLESS ýa-da VMESS kodlaryny ugradyň!")
        return
    
    try:
        # Kodlaryň arasyndaky artykmaç setirleri we boşluklary arassalaýarys
        lines = [line.strip() for line in user_text.split('\n') if line.strip()]
        clean_text = "\n".join(lines) + "\n"
        
        # Teksti Base64 formatyna çalt we ýalňyşsyz öwürýäris
        text_bytes = clean_text.encode('utf-8')
        base64_bytes = base64.b64encode(text_bytes)
        base64_string = base64_bytes.decode('utf-8')
        
        # Jogap hatyny taýynlaýarys (Telegramda aňsat göçüriler ýaly Markdown formatda)
        response_text = (
            "✅ **Base64 Podpiska Taýyn Boldy!**\n\n"
            "👇 Aşakdaky kody doly göçürip (copy) alyň we Happy VPN programmasynyň 'Subscription' bölümine goýuň:\n\n"
            f"`{base64_string}`"
        )
        
        bot.reply_to(message, response_text, parse_mode='Markdown')
        
    except Exception as e:
        bot.reply_to(message, f"❌ Ýalňyşlyk ýüze çykdy: {str(e)}")

# Boty hemişelik işledip durýan durnukly funksiýa
if __name__ == '__main__':
    print("Bot üstünlikli işledildi...")
    bot.infinity_polling()
