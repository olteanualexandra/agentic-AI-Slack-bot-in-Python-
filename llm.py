import os
from openrouter import OpenRouter
from time import sleep
from db import get_session, SystemPrompt, Message
from commands import list_topics
from tools import handle_tool_request

OPEN_ROUTER_TOKEN = os.getenv("OPEN_ROUTER_TOKEN")
OPEN_ROUTER_MODEL = os.getenv("OPEN_ROUTER_MODEL")
MAX_RETRY_COUNTER = int(os.getenv("OPEN_ROUTER_MAX_RETRY_COUNTER", 3))


def chat(message_chain) -> str:
    retry_counter = 0

    while retry_counter < MAX_RETRY_COUNTER:
        try:
            with OpenRouter(api_key=OPEN_ROUTER_TOKEN) as client:
                response = client.chat.send(
                    model=OPEN_ROUTER_MODEL,
                    messages=message_chain,
                    temperature=0.1,
                )
                return response.choices[0].message.content
        except:
            sleep(2)
            retry_counter += 1

    return "oops, the model seems unreachable. please try again."


def append_message(context, user_id, role, message):
    with get_session() as session:
        msg = Message(user_id=user_id, role=role, message=message)
        session.add(msg)

    context.append({"role": role, "content": message})


def handle_exchange(event):
    user_id = event["user"]
    context = []

    with get_session() as session:
        system_prompts = session.query(SystemPrompt).filter_by(enabled=True).all()
        for prompt in system_prompts:
            context.append({"role": "system", "content": prompt.content})

        available_topics = f"My available topics are: {list_topics(user_id)}"
        context.append({"role": "user", "content": available_topics})

        messages = (
            session.query(Message).filter_by(user_id=user_id).order_by(Message.id).all()
        )
        for message in messages:
            context.append({"role": message.role, "content": message.message})

        msg = Message(user_id=user_id, role="user", message=event.get("text"))
        session.add(msg)

    context.append({"role": "user", "content": event.get("text")})

    response = "oops, the model is asleep..."

    while True:
        response = chat(context)
        append_message(context, user_id, "assistant", response)

        is_tool_request = response.split(":")[0] == "TOOL_REQUEST"

        if not is_tool_request:
            break

        tool_response = handle_tool_request(user_id, response)

        append_message(context, user_id, "user", tool_response)

    return response
