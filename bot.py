import os

from threading import Thread, Event
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from slack_sdk import WebClient
from time import sleep

from dotenv import load_dotenv

from db import init_db

load_dotenv()

from commands import handle_command
from llm import handle_exchange

SLACK_APP_TOKEN = os.getenv("SLACK_APP_TOKEN")
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
HOME_PATH = os.getenv("HOME_PATH")
init_db()

app = App(token=SLACK_BOT_TOKEN)
client = WebClient(token=SLACK_BOT_TOKEN)




def is_command(message: str) -> bool:
    return message.startswith("$")


@app.event("message")
def handle_dm_message(event, say):
    if event.get("channel_type") != "im" or "bot_id" in event:
        return

    try:
        if is_command(event.get("text")):
            say("on it!")
            result = handle_command(event)
        else:    
            result = handle_exchange(event)

        say(result)
    except Exception as e:
        print(e)
        say("ooops, something went wrong - please try again")


if __name__ == "__main__":
    handler = SocketModeHandler(app, SLACK_APP_TOKEN)
    handler.start()
