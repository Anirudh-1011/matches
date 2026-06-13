import json
from pathlib import Path

INPUT_FILE = "3857254.json"
OUTPUT_FILE = "processed_3857254.json"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    events = json.load(f)

important_events = []

for e in events:
    event_type = e.get("type", {}).get("name")
    minute = e.get("minute")
    second = e.get("second")
    team = e.get("team", {}).get("name")
    player = e.get("player", {}).get("name")

    # GOALS
    if event_type == "Shot":
        outcome = e.get("shot", {}).get("outcome", {}).get("name")

        if outcome == "Goal":
            important_events.append({
                "minute": minute,
                "second": second,
                "event_type": "goal",
                "team": team,
                "player": player
            })

    # YELLOW / RED CARDS
    elif event_type == "Bad Behaviour":
        card = e.get("bad_behaviour", {}).get("card", {}).get("name")

        important_events.append({
            "minute": minute,
            "second": second,
            "event_type": card,
            "team": team,
            "player": player
        })

    # SUBSTITUTIONS
    elif event_type == "Substitution":
        replacement = (
            e.get("substitution", {})
            .get("replacement", {})
            .get("name")
        )

        important_events.append({
            "minute": minute,
            "second": second,
            "event_type": "substitution",
            "team": team,
            "player_out": player,
            "player_in": replacement
        })

    # FOULS
    elif event_type == "Foul Committed":
        important_events.append({
            "minute": minute,
            "second": second,
            "event_type": "foul",
            "team": team,
            "player": player
        })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(important_events, f, indent=2)

print(f"Saved {len(important_events)} events to {OUTPUT_FILE}")