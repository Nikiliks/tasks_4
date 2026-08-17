import random


def chat_bot(message):
    response_dict = {
        "как дела?": "У меня всё хорошо, спасибо! А у тебя?",
        "что ты умеешь?": "Я могу отвечать на простые вопросы.",
        "кто ты?": "Я чат-бот, созданный для общения с пользователями.",
        "помощь": "Я могу отвечать на приветствия и прощания. Просто напиши что-нибудь!",
    }

    random_response = [
        "Интересный вопрос!",
        "Я не уверен, что могу ответить на это.",
        "Попробуй спросить что-то другое.",
    ]

    unknown_answer = "Я не понимаю, что ты сказал."

    math_operations = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y if y != 0 else "На ноль делить нельзя!",
        "**": lambda x, y: x ** y,
        "sqrt": lambda x: x ** 0.5,
    }

    message = message.lower().replace("?", "")

    if "сколько будет" in message:
        parts = message.split()

        try:
            if len(parts) < 4:
                return "Введите выражение в формате: сколько будет 2 + 2"

            if parts[2] == "sqrt":
                number = float(parts[3])

                if number < 0:
                    return "Извините, нельзя извлечь обычный корень из отрицательного числа."

                return f"Результат: {math_operations['sqrt'](number)}"

            if len(parts) < 5:
                return "Введите выражение в формате: сколько будет 2 + 2"

            num_1 = float(parts[2])
            operation = parts[3]
            num_2 = float(parts[4])

            if operation not in math_operations:
                return "Извините, такая операция невозможна. Я знаю: +, -, *, /, **, sqrt."

            return f"Результат: {math_operations[operation](num_1, num_2)}"

        except ValueError:
            return "Пожалуйста, введите число."
        except IndexError:
            return "Введите выражение полностью. Например: сколько будет 2 + 2"
        except Exception:
            return "Произошла ошибка. Попробуйте ввести выражение еще раз."

    response = response_dict.get(message, unknown_answer)

    if response == unknown_answer:
        response = random.choice(random_response)

    return response