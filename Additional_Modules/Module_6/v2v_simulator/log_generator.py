from openai import OpenAI
import json
import os

def load_log_schemas(path="schemas/log_schemas.json"):
    with open(path, "r") as f:
        return json.load(f)

def build_prompt(user_profiles, event_type, start_time, end_time, log_types, schema_info):
    selected_schemas = {log: schema_info[log] for log in log_types}
    return f"""
Simulate realistic system log entries for a convoy event involving users.

Event Type: {event_type}
Time Range: {start_time} to {end_time}
Users: {json.dumps(user_profiles, indent=2)}

Return one or more entries for each of these logs: {log_types}
Schemas:
{json.dumps(selected_schemas, indent=2)}

Format:
{{ "logon_logoff": [...], "email": [...], ... }}
"""

from openai import OpenAI
import json
import os

def call_openai_for_logs(prompt):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))  # Set your API key in environment variable

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": (
                "You are a cyber-physical log simulator for a secure nuclear material convoy operation. "
                "Your job is to generate realistic system logs based on convoy events, insider threats, and typical user behavior. "
                "Each log entry must match the provided schema, follow a plausible timeline, and reflect natural human or system behavior. "
                "Only output JSON that maps directly to the requested log types. Do not invent logs that weren't requested."
            )},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    json_response = response.choices[0].message.content
    return json.loads(json_response)
