# state.py

import json
import os
from config import STATE_FILE, CHANNEL_LIST


def load_state():
    if not os.path.exists(STATE_FILE):
        return {"index": 0}
    try:
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    except:
        return {"index": 0}


def save_state(state):
    try:
        with open(STATE_FILE, "w") as f:
            json.dump(state, f)
    except:
        pass


def get_active_channel():
    state = load_state()
    idx = state.get("index", 0)
    return CHANNEL_LIST[idx]


def switch_next_channel():
    state = load_state()
    idx = state.get("index", 0)
    idx = (idx + 1) % len(CHANNEL_LIST)
    state["index"] = idx
    save_state(state)
    return CHANNEL_LIST[idx]
