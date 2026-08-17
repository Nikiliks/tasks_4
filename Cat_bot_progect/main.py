import src.conditions as cont
import src.functions as func
from src.file_operations import save_conversation, load_conversation
from src.settings import load_settings, save_settings


settings = load_settings()

print("Привет, добро пожаловать в чат-бот!")
print(f"Привет, {settings['user_name']}!")

conversation = load_conversation()

while True:
    user_input = input()

    if user_input.lower() == "выход":
        print("До свидания! Хорошего дня!")
        save_conversation(conversation)
        break

    if user_input.lower().startswith("имя "):
        new_name = user_input[4:].strip()

        if new_name:
            settings["user_name"] = new_name
            save_settings(settings)
            print(f"Чат-бот: Запомнил. Теперь буду называть тебя {new_name}.")
        else:
            print("Чат-бот: Напиши имя после команды. Например: имя Алиса")

        continue

    if user_input.lower() == "настройки":
        print(f"Чат-бот: Имя: {settings['user_name']}, язык: {settings['language']}")
        continue

    greeting_response = cont.respond_to_greeting(user_input)

    if greeting_response != "Я не понимаю, что ты сказал.":
        response = greeting_response
    else:
        response = func.chat_bot(user_input)

    conversation.append(f"Вы: {user_input}")
    conversation.append(f"Чат-бот: {response}")

    print(f"Чат-бот: {response}")