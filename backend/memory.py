sessions = {}

def get_history(session_id):
    return sessions.get(session_id, [])

def update_history(session_id, user_msg, bot_msg):
    if session_id not in sessions:
        sessions[session_id] = []

    sessions[session_id].append({
        "user": user_msg,
        "assistant": bot_msg
    })

    # Keep last 5 messages
    sessions[session_id] = sessions[session_id][-5:]