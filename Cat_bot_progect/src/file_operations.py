def save_conversation(conversation):
    with open("conversation.txt", "w", encoding="utf-8") as file:
        for line in conversation:
            file.write(line + "\n")

def load_conversation():
    try:
        with open("conversation.txt", "r", encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        print("Файл не найден")
        return []
