import os
import telebot
from telebot import types

# تم دمج التوكن الجديد الخاص بك بنجاح
BOT_TOKEN = "8766206310:AAEPfHhn6gw61cCDpgc2hHTTtvmW-U00zXU"
bot = telebot.TeleBot(BOT_TOKEN)

# بيانات وهمية للتجربة (غداً سنربطها بالـ API الفعلي لتصبح حقيقية بعد الشحن)
users_data = {}

# 1. واجهة اختيار اللغة (تظهر عند أول دخول للبوت)
@bot.message_handler(commands=['start'])
def welcome_language(message):
    user_id = message.from_user.id
    if user_id not in users_data:
        users_data[user_id] = {"lang": None, "balance_rub": 0.0, "balance_usd": 0.0}
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_en = types.InlineKeyboardButton("English 🇱🇷", callback_data="lang_en")
    btn_ar = types.InlineKeyboardButton("العربية 🇾🇪", callback_data="lang_ar")
    btn_fa = types.InlineKeyboardButton("فارسي 🇮🇷", callback_data="lang_fa")
    btn_hi = types.InlineKeyboardButton("🔑 हिन्दी", callback_data="lang_hi")
    btn_bn = types.InlineKeyboardButton("বাংলা 🇧🇩", callback_data="lang_bn")
    markup.add(btn_en, btn_ar, btn_fa, btn_hi, btn_bn)
    
    bot.send_message(message.chat.id, "• Hello, choose language: | يرجى اختيار اللغة ↓", reply_markup=markup)

# الاستجابة للضغط على الأزرار الشفافة (Callback)
@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    user_id = call.from_user.id
    chat_id = call.message.chat_id
    message_id = call.message.message_id

    if user_id not in users_data:
        users_data[user_id] = {"lang": "ar", "balance_rub": 0.0, "balance_usd": 0.0}

    # عند اختيار اللغة العربية
    if call.data == "lang_ar":
        users_data[user_id]["lang"] = "ar"
        bot.answer_callback_query(call.id, "تم تعيين اللغة العربية بنجاح ✓", show_alert=False)
        show_main_menu(chat_id, user_id, message_id)

    # عند الضغط على عروض الواتساب
    elif call.data == "v_whatsapp":
        show_whatsapp_offers(chat_id, user_id, message_id)

    # عند اختيار دولة البرازيل للتجربة كمثال مطابق للفيديو
    elif call.data == "buy_brazil":
        bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=" Trying to buy number... 25%")
        bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=" Trying to buy number... 56%")
        bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=" Trying to buy number... 100%")
        show_number_control(chat_id, message_id)

    # عند الضغط على إلغاء الطلب
    elif call.data == "cancel_order":
        bot.answer_callback_query(call.id, "تم إلغاء الطلب بنجاح")
        show_main_menu(chat_id, user_id, message_id)
        
    # العودة للقائمة الرئيسية
    elif call.data == "back_main":
        show_main_menu(chat_id, user_id, message_id)

# دالة عرض القائمة الرئيسية المطابقة للفيديو تماماً
def show_main_menu(chat_id, user_id, message_id):
    rub = users_data[user_id]["balance_rub"]
    usd = users_data[user_id]["balance_usd"]
    
    text = (
        f"• القائمة الرئيسية 🏛️\n"
        f"🙋‍♂️ مرحباً بك يا بو ردفان في بوتك الجديد!\n\n"
        f"👤 : `{user_id}`\n"
        f"🅿️ : {rub} P\n"
        f"💵 : {usd} $\n\n"
        f"📌 قنوات البوت وتحديثات السيرفرات:\n"
        f"🧷 [قناة البوت الرسمية](https://t.me/example) | [قناة التفعيلات](https://t.me/example)\n"
        f"🧑‍💻 [قناة شرح الاستخدام](https://t.me/example) | 🇨🇦 [قناة التوفر المتقطع](https://t.me/example)\n\n"
        f"•┈┈┈┈•{'{ NUMBER SMS }'}•┈┈┈┈•"
    )
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    m1 = types.InlineKeyboardButton("شراء رقم افتراضي ☎️", callback_data="buy_num")
    m2 = types.InlineKeyboardButton("عروض WhatsApp 🔥", callback_data="v_whatsapp")
    m3 = types.InlineKeyboardButton("جاهز Telegram 🔹", callback_data="v_telegram")
    m4 = types.InlineKeyboardButton("🔄 السيرفرات الأكثر مبيعاً 🔄", callback_data="best_servers")
    m5 = types.InlineKeyboardButton("• شحن الرصيد 💰 •", callback_data="charge")
    m6 = types.InlineKeyboardButton("• الأكثر توفراً 💀 •", callback_data="most_avail")
    m7 = types.InlineKeyboardButton("🛰️ الرشق وشحن الألعاب والبرامج 🛰️", callback_data="reshaq")
    m8 = types.InlineKeyboardButton("🔹 اربح روبل مجاناً 💎", callback_data="earn_free")
    m9 = types.InlineKeyboardButton("الدعم 👨‍💻 •", callback_data="support")
    m10 = types.InlineKeyboardButton("• تحويل رصيد 💸 •", callback_data="transfer")
    m11 = types.InlineKeyboardButton("✓ إحصائيات الشراء الناجح ✓", callback_data="stats")
    m12 = types.InlineKeyboardButton("حسابي 🪪", callback_data="my_account")
    m13 = types.InlineKeyboardButton("• خدمات ومميزات أخرى 🛸 •", callback_data="other_services")
    
    markup.add(m1)
    markup.add(m2, m3)
    markup.add(m4)
    markup.add(m5, m6)
    markup.add(m7)
    markup.add(m8)
    markup.add(m9, m10)
    markup.add(m11)
    markup.add(m12)
    markup.add(m13)
    
    bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=text, reply_markup=markup, parse_mode="Markdown", disable_web_page_preview=True)

# دالة عرض عروض الواتساب والدول المتاحة للتجربة
def show_whatsapp_offers(chat_id, user_id, message_id):
    rub = users_data[user_id]["balance_rub"]
    text = f"• عروض WhatsApp 🔥\n• رصيدك: {rub} P\n\n• ماذا يشتري الآخرون؟ 🇾🇪 🇸🇦 🇪🇬\n• دول التوفر المتقطع 🇨🇦 🇺🇸"
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    d1 = types.InlineKeyboardButton("🇺🇸 الولايات المتحدة : P13", callback_data="buy_usa")
    d2 = types.InlineKeyboardButton("🎲 عشوائي : P10", callback_data="buy_random")
    d3 = types.InlineKeyboardButton("🇹🇷 تركيا : P10", callback_data="buy_turkey")
    d4 = types.InlineKeyboardButton("🇪🇬 مصر : P13", callback_data="buy_egypt")
    d5 = types.InlineKeyboardButton("🇧🇷 البرازيل : P5", callback_data="buy_brazil")
    d6 = types.InlineKeyboardButton("🇾🇪 اليمن : P2", callback_data="buy_yemen")
    back = types.InlineKeyboardButton("🔙 عودة", callback_data="back_main")
    
    markup.add(d1)
    markup.add(d2, d3)
    markup.add(d4)
    markup.add(d5, d6)
    markup.add(back)
    
    bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=text, reply_markup=markup)

# دالة التحكم بالرقم المشترى (أزرار تفاعلية مثل الفيديو)
def show_number_control(chat_id, message_id):
    text = (
        f"📌 **رقم الطلب:** `68802792`\n"
        f"🗺️ **الدولة:** البرازيل 🇧🇷\n"
        f"☎️ **الرقم:** `+5517936236862`\n"
        f"⏳ **الكود:** قيد الانتظار ...\n"
        f" स्टेटस **الحالة:** RECEIVED...\n"
        f"💬 **التطبيق:** واتس اب - WHATSAPP 📲\n"
        f"💰 **السعر:** 3 P\n\n"
        f"⏰ أرسل السيرفر خلال 22hour سريع."
    )
    
    markup = types.InlineKeyboardMarkup(row_width=1)
    c1 = types.InlineKeyboardButton("🔄 تغيير الرقم 🔄", callback_data="buy_brazil")
    c2 = types.InlineKeyboardButton("📥 طلب الكود 📥", callback_data="request_code")
    c3 = types.InlineKeyboardButton("🌐 تحقق من الرقم في WhatsApp", url="http://wa.me/5517936236862")
    c4 = types.InlineKeyboardButton("❌ إلغاء الطلب ❌", callback_data="cancel_order")
    
    markup.add(c1, c2, c3, c4)
    bot.send_message(chat_id, text, reply_markup=markup, parse_mode="Markdown")

if __name__ == '__main__':
    print("
