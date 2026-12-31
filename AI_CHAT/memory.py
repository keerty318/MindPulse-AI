from collections import OrderedDict
from flask import session

user_messages = OrderedDict()


def initialize_memory(system_prompt):

    user_id = session["user_id"]

    if user_id not in user_messages:

        if len(user_messages) >= 100:
            user_messages.popitem(last=False)

        user_messages[user_id] = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]

    user_messages.move_to_end(user_id)


def add_user_message(user_message):

    user_id = session["user_id"]

    user_messages[user_id].append({
        "role": "user",
        "content": user_message
    })


def add_ai_message(ai_reply):

    user_id = session["user_id"]

    user_messages[user_id].append(ai_reply)

    history = user_messages[user_id]

    if len(history) > 21:
        user_messages[user_id] = history[:1] + history[-20:]


def get_chat_history():

    user_id = session["user_id"]

    return list(user_messages.get(user_id, []))