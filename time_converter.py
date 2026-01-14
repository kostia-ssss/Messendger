from datetime import datetime

def human_time(ts):
    now = datetime.now()
    dt = datetime.fromtimestamp(ts)
    diff = now - dt

    if diff.seconds < 60:
        return "just now"
    elif diff.seconds < 3600:
        return f"{diff.seconds // 60} minutes ago"
    elif diff.seconds < 86400:
        return f"{diff.seconds // 3600} hours ago"
    else:
        return dt.strftime("%Y-%m-%d")