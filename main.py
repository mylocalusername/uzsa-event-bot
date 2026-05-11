import telebot
from settings import *
from bot.config import BOT_TOKEN, ADMIN_ID
from bot.translations.translation import *
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup
import sqlite3
import csv

bot = telebot.TeleBot(BOT_TOKEN)
5
user_languages = {}
registration_steps = {}
user_context = {}
ADMIN_ID = 7258395463

def initialize_database():
    conn = sqlite3.connect('data/events.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            date TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER,
            user_name TEXT,
            user_phone TEXT,
            telegram_nickname TEXT
        )
    ''')
    conn.commit()
    conn.close()

initialize_database()

def add_registration(event_id, user_name, user_phone, telegram_nickname):
    conn = sqlite3.connect('events.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO registrations (event_id, user_name, user_phone, telegram_nickname) VALUES (?, ?, ?, ?)',
                   (event_id, user_name, user_phone, telegram_nickname))
    conn.commit()
    conn.close()

def add_event(name, description, date):
    conn = sqlite3.connect('events.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO events (name, description, date) VALUES (?, ?, ?)', (name, description, date))
    conn.commit()
    conn.close()

def delete_event(event_id):
    conn = sqlite3.connect('events.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM events WHERE id = ?', (event_id,))
    conn.commit()
    conn.close()


def list_events():
    conn = sqlite3.connect('events.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM events')
    events = cursor.fetchall()
    conn.close()
    return events

@bot.message_handler(commands=['start'])
def start_command(message):
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("Uzbek 🇺🇿", callback_data="language_uzbek"),
        InlineKeyboardButton("Russian 🇷🇺", callback_data="language_russian"),
        InlineKeyboardButton("English 🇬🇧", callback_data="language_english"),
        InlineKeyboardButton("Korean 🇰🇷", callback_data="language_korean")
    )
    msg = bot.send_message(message.chat.id, "Choose your language:", reply_markup=markup)
    user_context[message.from_user.id] = msg.message_id

@bot.callback_query_handler(func=lambda call: call.data.startswith('language_'))
def handle_language_selection(call):
    language_options = {
        "language_uzbek": 'uzbek',
        "language_russian": 'russian',
        "language_english": 'english',
        "language_korean": 'korean'
    }

    user_languages[call.from_user.id] = language_options[call.data]

    # Delete the previous language selection message
    if user_context.get(call.from_user.id):
        try:
            bot.delete_message(call.message.chat.id, user_context[call.from_user.id])
            del user_context[call.from_user.id]  # Clear the context after successful deletion
        except Exception as e:
            print(f"Failed to delete message: {e}")  # Log the exception for debugging
            del user_context[call.from_user.id]  # Clear the context even if deletion fails

    # Send the welcome message and main menu options
    msg = display_main_menu(call.message.chat.id, user_languages[call.from_user.id])

def display_main_menu(chat_id, language):
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("📁 " + translations[language]['projects_button'], callback_data='projects'),
        InlineKeyboardButton("📝 " + translations[language]['register_button'], callback_data='register'),
        InlineKeyboardButton("ℹ️ " + translations[language]['about_us'], callback_data='about_us'),
        InlineKeyboardButton("📞 " + translations[language]['contacts_button'], callback_data='contacts'),
        InlineKeyboardButton("🤝 " + translations[language]['partners'], callback_data='partners'),
    )

    if chat_id == ADMIN_ID:
        markup.add(InlineKeyboardButton("🛠️ Admin Panel", callback_data='admin_panel'))

    msg = bot.send_message(chat_id, translations[language]['welcome'], reply_markup=markup)
    return msg.message_id

def check_language(call):
    language = user_languages.get(call.from_user.id)
    if language is None:
        bot.send_message(call.message.chat.id, "Please select a valid language.")
        return None
    return language

@bot.callback_query_handler(func=lambda call: call.data == 'register')
def handle_register_selection(call):
    language = check_language(call)
    if language is None:
        return

    events = list_events()
    if not events:
        msg = bot.send_message(call.message.chat.id, "No events available for registration.")
        bot.delete_message(call.message.chat.id, msg.message_id)
        return

    markup = InlineKeyboardMarkup(row_width=1)
    for event in events:
        event_id, name, description, date = event
        markup.add(InlineKeyboardButton(f"{name} - {date}", callback_data=f'register_event_{event_id}'))

    markup.add(InlineKeyboardButton("🏠 Main Menu", callback_data='main_menu'))
    msg = bot.send_message(call.message.chat.id, "Please select an event to register:", reply_markup=markup)
    bot.delete_message(call.message.chat.id, call.message.message_id)

@bot.callback_query_handler(func=lambda call: call.data.startswith('register_event_'))
def handle_event_selection(call):
    event_id = int(call.data.split('_')[2])
    registration_steps[call.from_user.id] = {'event_id': event_id, 'step': 1}

    # Only set the step, do not send a message here
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("🔙 Back", callback_data='register'),
        InlineKeyboardButton("🏠 Main Menu", callback_data='main_menu')
    )

    msg = bot.send_message(call.message.chat.id, "Please enter your name:", reply_markup=markup)

@bot.message_handler(func=lambda message: message.from_user.id in registration_steps)
def handle_registration_input(message):
    user_id = message.from_user.id
    step = registration_steps[user_id]['step']

    if step == 1:
        registration_steps[user_id]['name'] = message.text
        registration_steps[user_id]['step'] = 2  # Move to step 2

        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(
            InlineKeyboardButton("🔙 Back", callback_data=f'register_event_{registration_steps[user_id]["event_id"]}'),
            InlineKeyboardButton("🏠 Main Menu", callback_data='main_menu')
        )

        bot.send_message(message.chat.id, "Please enter your phone number:", reply_markup=markup)

    elif step == 2:
        registration_steps[user_id]['phone'] = message.text

        name = registration_steps[user_id]['name']
        phone = registration_steps[user_id]['phone']
        event_id = registration_steps[user_id]['event_id']
        telegram_nickname = message.from_user.username or "N/A"

        # Save to database
        add_registration(event_id, name, phone, telegram_nickname)

        bot.send_message(message.chat.id, "✅ Registration successful! Thank you.")

        # Clean up
        del registration_steps[user_id]



@bot.callback_query_handler(func=lambda call: call.data == 'confirm_registration')
def confirm_registration(call):
    user_id = call.from_user.id
    event_id = registration_steps[user_id]['event_id']
    name = registration_steps[user_id]['name']
    phone = registration_steps[user_id]['phone']
    telegram_nickname = call.from_user.username if call.from_user.username else "N/A"

    add_registration(event_id, name, phone, telegram_nickname)
    msg = bot.send_message(call.message.chat.id, "Registration successful! Thank you for registering.")

    del registration_steps[user_id]
##-----------------------------------------------------------
@bot.callback_query_handler(func=lambda call: call.data == 'admin_panel')
def admin_panel(call):
    if call.from_user.id == ADMIN_ID:
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(
            InlineKeyboardButton("➕ Add Event", callback_data='add_event'),
            InlineKeyboardButton("➖ Delete Event", callback_data='delete_event'),
            InlineKeyboardButton("📋 List Events", callback_data='list_events'),
            InlineKeyboardButton("📥 Download Registrations", callback_data='download_registrations'),
            InlineKeyboardButton("🔙 Back", callback_data='back')
        )
        msg = bot.send_message(call.message.chat.id, "Admin Panel:", reply_markup=markup)
        bot.delete_message(call.message.chat.id, call.message.message_id)
    else:
        msg = bot.send_message(call.message.chat.id, "You are not authorized to access the admin panel.")
        bot.delete_message(call.message.chat.id, msg.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'add_event')
def handle_add_event(call):
    if call.from_user.id != ADMIN_ID:
        msg = bot.send_message(call.message.chat.id, "Unauthorized access.")
        bot.delete_message(call.message.chat.id, msg.message_id)
        return

    msg = bot.send_message(call.message.chat.id, "Please provide event details in the format: Name, Description, Date")
    bot.register_next_step_handler(msg, process_add_event)
    user_context[call.from_user.id] = 'add_event'

def process_add_event(message):
    try:
        name, description, date = message.text.split(', ')
        add_event(name, description, date)
        msg = bot.send_message(message.chat.id, "Event added successfully.")
        bot.delete_message(message.chat.id, msg.message_id)
        user_context.pop(message.from_user.id, None)
    except ValueError:
        msg = bot.send_message(message.chat.id, "Please use the correct format: Name, Description, Date.")
        bot.delete_message(message.chat.id, msg.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'delete_event')
def handle_delete_event(call):
    if call.from_user.id != ADMIN_ID:
        msg = bot.send_message(call.message.chat.id, "Unauthorized access.")
        bot.delete_message(call.message.chat.id, msg.message_id)
        return

    msg = bot.send_message(call.message.chat.id, "Please provide the event ID to delete:")
    bot.register_next_step_handler(msg, process_delete_event)
    user_context[call.from_user.id] = 'delete_event'

def process_delete_event(message):
    try:
        event_id = int(message.text)
        delete_event(event_id)
        msg = bot.send_message(message.chat.id, "Event deleted successfully.")
        bot.delete_message(message.chat.id, msg.message_id)
        user_context.pop(message.from_user.id, None)
    except Exception as e:
        msg = bot.send_message(message.chat.id, "Error deleting event. Please ensure the event ID is correct.")
        bot.delete_message(message.chat.id, msg.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'list_events')
def handle_list_events(call):
    if call.from_user.id != ADMIN_ID:
        msg = bot.send_message(call.message.chat.id, "Unauthorized access.")
        bot.delete_message(call.message.chat.id, msg.message_id)
        return

    events = list_events()
    if events:
        event_list = "\n".join([f"ID: {event[0]}, Name: {event[1]}, Description: {event[2]}, Date: {event[3]}" for event in events])
        msg = bot.send_message(call.message.chat.id, "Current events:\n" + event_list)
    else:
        msg = bot.send_message(call.message.chat.id, "No events found.")

@bot.callback_query_handler(func=lambda call: call.data == 'download_registrations')
def handle_download_registrations(call):
    if call.from_user.id != ADMIN_ID:
        msg = bot.send_message(call.message.chat.id, "Unauthorized access.")
        bot.delete_message(call.message.chat.id, msg.message_id)
        return

    msg = bot.send_message(call.message.chat.id, "Please provide the event ID to download registrations:")
    bot.register_next_step_handler(msg, process_download_registrations)
    user_context[call.from_user.id] = 'download_registrations'

import csv

def download_registrations(event_id):
    conn = sqlite3.connect('events.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_name, user_phone, telegram_nickname FROM registrations WHERE event_id = ?', (event_id,))
    registrations = cursor.fetchall()
    conn.close()

    filename = f"registrations_event_{event_id}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Name', 'Phone', 'Telegram'])
        writer.writerows(registrations)

    return filename


def process_download_registrations(message):
    try:
        event_id = int(message.text)
        filename = download_registrations(event_id)
        with open(filename, 'rb') as f:
            bot.send_document(message.chat.id, f)
        user_context.pop(message.from_user.id, None)
    except Exception as e:
        msg = bot.send_message(message.chat.id, "Error downloading registrations. Please ensure the event ID is correct.")
        bot.delete_message(message.chat.id, msg.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'projects')
def handle_projects_selection(call):
    language = check_language(call)
    if language is None:
        return

    project_buttons = []
    project_list_message = f"{translations[language]['Listed below are the projects:']}\n\n"

    for project_name in projects[language].keys():
        project_buttons.append(
            InlineKeyboardButton(project_name, callback_data=f'project_{project_name}_{language}')
        )
        project_list_message += f" • {project_name}\n"

    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(*project_buttons)

    msg = bot.send_message(call.message.chat.id, project_list_message, reply_markup=markup)
    bot.delete_message(call.message.chat.id, call.message.message_id)

@bot.callback_query_handler(func=lambda call: call.data.startswith('project_'))
def handle_project_details(call):
    _, project_name, language = call.data.split('_')
    project_info = projects[language].get(project_name)

    if project_info:
        response_message = (
            f"*{project_name}*\n\n"
            f"{project_info['description']}\n\n"
            f"[{project_name}]({project_info['link']})"
        )

        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton("Main Menu", callback_data='main_menu'),
            InlineKeyboardButton("Back", callback_data='projects')
        )

        msg = bot.send_message(call.message.chat.id, response_message, reply_markup=markup, parse_mode="Markdown")
        bot.delete_message(call.message.chat.id, call.message.message_id)
    else:
        msg = bot.send_message(call.message.chat.id, "Project details not found.")
        bot.delete_message(call.message.chat.id, msg.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'main_menu')
def handle_main_menu_selection(call):
    bot.delete_message(call.message.chat.id, call.message.message_id)  # Delete the previous message
    display_main_menu(call.message.chat.id, user_languages[call.from_user.id])

@bot.callback_query_handler(func=lambda call: call.data == 'back')
def handle_back_selection(call):
    user_id = call.from_user.id

    # Attempt to delete the previous message if it exists
    if user_context.get(user_id):
        try:
            bot.delete_message(call.message.chat.id, user_context[user_id])
            del user_context[user_id]  # Clear the context after successful deletion
        except Exception as e:
            print(f"Failed to delete message: {e}")  # Log the exception for debugging
            del user_context[user_id]  # Clear the context even if deletion fails

    # Handle the specific back navigation scenarios
    if user_context.get(user_id) == 'about_us':
        msg = bot.send_message(call.message.chat.id, "About Us details...")
        bot.delete_message(call.message.chat.id, msg.message_id)
        display_main_menu(call.message.chat.id, user_languages[user_id])
    elif user_context.get(user_id) == 'news':
        display_main_menu(call.message.chat.id, user_languages[user_id])
    elif user_context.get(user_id) == 'register':
        msg = bot.send_message(call.message.chat.id, "Please select an event to register:")
        bot.delete_message(call.message.chat.id, msg.message_id)
    elif user_context.get(user_id) == 'event_registration':
        del registration_steps[user_id]
        msg = bot.send_message(call.message.chat.id, "Registration cancelled. Please select an event to register:")
        bot.delete_message(call.message.chat.id, msg.message_id)
    else:
        # Show the language selection again
        start_command(call.message)

@bot.callback_query_handler(func=lambda call: call.data.startswith('interested_'))
def handle_interested_selection(call):
    _, project_name, language = call.data.split('_')
    msg = bot.send_message(call.message.chat.id, f"You expressed interest in '{project_name}'. We will notify you about updates!")
    bot.delete_message(call.message.chat.id, msg.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'contacts')
def handle_contacts_selection(call):
    language = check_language(call)
    if language is None:
        return

    contacts_message = (f"{contacts[language]['info']} \n\n"
                        f"{contacts[language]['group']} \n\n"
                        f"{contacts[language]['ijtimoiy tarmoqlarimiz']} \n"
                        f"{contacts[language]['instagram']} \n"
                        f"{contacts[language]['telegram']} \n"
                        f"{contacts[language]['youtube']} \n\n"
                        f"{contacts[language]['partners']}")

    markup = InlineKeyboardMarkup()
    button_main = InlineKeyboardButton("🏠 " + translations[language]['main_menu'], callback_data='main_menu')
    markup.add(button_main)

    msg = bot.send_message(call.message.chat.id, contacts_message, reply_markup=markup)
    bot.delete_message(call.message.chat.id, call.message.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'partners')
def handle_partners_selection(call):
    language = check_language(call)
    if language is None:
        return

    partners_data = (f"{partners[language]['name']} \n\n"
                     f"{partners[language]['info']} \n\n"
                     f"{partners[language]['contacts']}")

    markup = InlineKeyboardMarkup()
    button_main = InlineKeyboardButton("🏠 " + translations[language]['main_menu'], callback_data='main_menu')
    markup.add(button_main)

    msg = bot.send_message(call.message.chat.id, partners_data, reply_markup=markup)
    bot.delete_message(call.message.chat.id, call.message.message_id)

@bot.callback_query_handler(func=lambda call: call.data == 'about_us')
def handle_about_selection(call):
    language = check_language(call)
    if language is None:
        return

    about_us_message = (f"{about[language]['info']}")

    markup = InlineKeyboardMarkup()
    button_main = InlineKeyboardButton("🏠 " + translations[language]['main_menu'], callback_data='main_menu')
    markup.add(button_main)

    msg = bot.send_message(call.message.chat.id, about_us_message, reply_markup=markup)
    bot.delete_message(call.message.chat.id, call.message.message_id)

def main():
    bot.polling(none_stop=True)

if __name__ == "__main__":
    main()

"""about_us_message = {
        "video_url": "image/Busa_video.MP4",
        "text": f"{about[language]['info']}"
    }

    markup = InlineKeyboardMarkup()
    button_main = InlineKeyboardButton("🏠 " + translations[language]['main_menu'], callback_data='main_menu')
    markup.add(button_main)
        
    msg = bot.send_video(
        chat_id=call.message.chat.id,
        video=open(about_us_message["video_url"], 'rb'),
        caption=about_us_message["text"],
        reply_markup=markup
    )"""
