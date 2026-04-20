import os
import requests

from shutil import rmtree
from db import get_session, Message

HOME_PATH = os.getenv("HOME_PATH")
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")


def get_user_home(user_id):
    return os.path.join(HOME_PATH, user_id)


def validate_user_home(user_id):
    user_home = get_user_home(user_id)

    if(not os.path.exists(user_home)):
      os.makedirs(user_home)

def list_topics(user_id):
    user_home_path = get_user_home(user_id)
    files = [
        f
        for f in os.listdir(user_home_path)
        if os.path.isdir(os.path.join(user_home_path, f))
    ]
    return "\n".join(files) if len(files) > 0 else "you don't have any topics yet"


def list_topic_files(user_id, topic):
    topic_path = os.path.join(get_user_home(user_id), topic)

    if not os.path.isdir(topic_path):
        return f"topic {topic} does not exist"

    files = [
        f for f in os.listdir(topic_path) if os.path.isfile(os.path.join(topic_path, f))
    ]
    return "\n".join(files) if len(files) > 0 else f"no files in topic yet"


def create_topic(user_id, topic):
    user_home_path = get_user_home(user_id)

    topic_path = os.path.join(user_home_path, topic)
    if not os.path.exists(topic_path):
        os.makedirs(topic_path)
    else:
        return f"topic {topic} already exists"

    return f"created new topic: {topic}"


def remove_topic(user_id, topic):
    topic_path = os.path.join(get_user_home(user_id), topic)

    if os.path.isdir(topic_path):
        rmtree(topic_path)


def remove_topic_file(user_id, topic, file):
    file_path = os.path.join(get_user_home(user_id), topic, file)

    if os.path.isfile(file_path):
        os.remove(file_path)


def store_user_file(user_id, topic, file_name, file_content):
    user_home_path = get_user_home(user_id)

    file_path = os.path.join(user_home_path, topic, file_name)

    with open(file_path, "wb+") as f:
        f.write(file_content)


def add_topic_files(user_id, topic, files):
    file_names = []

    for file in files:
        file_id = file["id"]
        file_name = file["name"]
        file_url = file["url_private"]

        response = requests.get(
            file_url,
            headers={"Authorization": f"Bearer {SLACK_BOT_TOKEN}"},
        )

        store_user_file(user_id, topic, file_name, response.content)
        file_names.append(file_name)

    return (
        f"stored in {topic}: {"\n".join(file_names)}"
        if len(file_names) > 0
        else "you forgot to add files"
    )

def clear_session(user_id):
    try:
        with get_session() as session:
            session.query(Message).filter_by(user_id=user_id).delete()
        return True
    except Exception as e:
        print(e)
        return False


def handle_command(event):
    user_message = event.get("text").split(" ")
    user_id = event["user"]

    validate_user_home(user_id)

    command = user_message[0]

    if command == "$topics":
        return f"your topics are:\n{list_topics(user_id)}"
    elif command == "$list":
        topic = user_message[1]
        return f"files in {topic}:\n{list_topic_files(user_id, topic)}"
    elif command == "$topic":
        topic = user_message[1]
        return create_topic(user_id, topic)
    elif command == "$store":
        topic = user_message[1]
        user_files = add_topic_files(user_id, topic, event.get("files", []))
        return user_files
    elif command == "$remove":
        topic = user_message[1]

        if len(user_message) == 3:
            file = user_message[2]
            remove_topic_file(user_id, topic, file)
            return f"removed topic file {topic}/{file}"
        else:
            remove_topic(user_id, topic)
            return f"removed topic {topic}"
    elif command == "$clear":
        result = clear_session(user_id)
        return "session cleared" if result else "there was an issue clearing the session"
    else:
        return "command not found :("


