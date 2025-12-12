# editing_patterns.py

TRANSITIONS = [
    "jump cut",
    "flash cut",
    "speed ramp",
    "swipe transition"
]

EDITING_RHYTHMS = [
    "fast",
    "moderate",
    "slow"
]

CAPTION_STYLES = [
    "bold white",
    "yellow highlight",
    "animated pop captions"
]

def get_editing_patterns():
    return {
        "transitions": TRANSITIONS,
        "rhythms": EDITING_RHYTHMS,
        "captions": CAPTION_STYLES
    }
