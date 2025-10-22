import json
from openai import OpenAI
from datetime import datetime
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))  # Set your API key in environment variable

def load_employees(path="data/scenario2/employees.json"):
    with open(path, "r") as f:
        return json.load(f)

def generate_ai_events(n_events=20, start_time="2025-03-17T06:00:00", end_time="2025-03-28T22:00:00", out_path="data/scenario2/event_candidates.json"):
    employees = load_employees()
    prompt = f"""
You are a simulation engine for operational nuclear convoys. Generate {n_events} realistic operational events involving up to 3 employees per event.

Constraints:
- All events must occur between {start_time} and {end_time}.
- Each event must include:
  - event_id (EVT-XXXX)
  - event_type (e.g., file_transfer, diagnostics, firmware_update, maintenance)
  - participants (list of usernames)
  - start_time (ISO8601 format)
  - end_time (ISO8601 format)
  - notes (brief scenario description)

Use the following employees:
{json.dumps(employees, indent=2)}

Return the events as a JSON array. Each object should include the above fields exactly.
"""

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You generate simulation events for nuclear convoy operations."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    content = response.choices[0].message.content
    try:
        events = json.loads(content)
        with open(out_path, "w") as f:
            json.dump(events, f, indent=2)
        print(f"✅ Generated {len(events)} events and saved to {out_path}")
    except Exception as e:
        print("❌ Failed to parse AI response as JSON.")
        print(content)
        raise e

if __name__ == "__main__":
    generate_ai_events()
