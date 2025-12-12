# narrative_tester.py

def apply_narrative_hooks(script_text):
    """
    Creates script variations using different common viral hooks.
    """
    hooks = [
        "Question Hook",
        "Story Hook",
        "Shock Hook",
        "List Hook"
    ]

    variations = [f"{hook}: {script_text}" for hook in hooks]
    return variations


if __name__ == "__main__":
    for v in apply_narrative_hooks("AI changed everything..."):
        print(v)
