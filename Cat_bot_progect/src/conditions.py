def respond_to_greeting(massage):
    greeting = ["привет", "здравствуй", "добрый день", "доброе утро", "добрый вечер"]
    farewell = ["пока", "до свидания", "увидимся", "до встречи", "прощай"]

    if massage.lower() in greeting:
        return "И тебе привет!"
    elif massage.lower() in farewell:
        return "До свидания! Хорошего дня!"
    else:
        return "Я не понимаю, что ты сказал."
