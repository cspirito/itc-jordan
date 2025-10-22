import json
from collections import defaultdict

def consolidate_observables(input_file, output_file):
    with open(input_file, 'r') as f:
        data = json.load(f)

    consolidated = {}
    
    for obs in data:
        obs_id = obs['id']
        if obs_id not in consolidated:
            consolidated[obs_id] = {
                "id": obs_id,
                "text": obs.get("text", ""),
                "sources": set(obs.get("sources", [])),
                "tags": set(obs.get("tags", [])),
                "related_to": set(obs.get("related_to", [])),
                "digitally_detectable": obs.get("digitally_detectable", None)
            }
        else:
            consolidated[obs_id]["sources"].update(obs.get("sources", []))
            consolidated[obs_id]["tags"].update(obs.get("tags", []))
            consolidated[obs_id]["related_to"].update(obs.get("related_to", []))
            if obs.get("digitally_detectable") is True:
                consolidated[obs_id]["digitally_detectable"] = True

    # Convert sets back to lists
    output_data = []
    for obs in consolidated.values():
        output_data.append({
            "id": obs["id"],
            "text": obs["text"],
            "sources": sorted(obs["sources"]),
            "digitally_detectable": obs["digitally_detectable"],
            "tags": sorted(obs["tags"]),
            "related_to": sorted(obs["related_to"])
        })

    with open(output_file, 'w') as f:
        json.dump(output_data, f, indent=2)

    print(f"Consolidated {len(output_data)} observables written to {output_file}")

# Example usage:
consolidate_observables("observables.json", "observables_consolidated.json")

