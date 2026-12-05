import json
from fastapi.encoders import jsonable_encoder
from .models import Message

DATA_FILE = "chat.json"

def read_all() -> list[Message]:

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        # Перетворити json на список об'єктів
        objects = json.load(f)
        # Створити список повідомлень
        return [Message(**message) for message in objects]



def write_all(messages: list[Message]) -> None:

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        # Перетворити список повідомлень на json
        json_str = jsonable_encoder(messages)
        # Зберігти json у файлі
        json.dump(json_str, f, ensure_ascii=False, indent=4)


