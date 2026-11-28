import json
from apify_client import ApifyClient
from config.settings import APIFY_TOKEN, APIFY_ACTOR_ID, APIFY_INPUT_JSON

def fetch_records():
    if not APIFY_TOKEN or not APIFY_ACTOR_ID:
        raise RuntimeError("Set APIFY_TOKEN and APIFY_ACTOR_ID in your .env file.")
    try:
        actor_input = json.loads(APIFY_INPUT_JSON or "{}")
    except json.JSONDecodeError as exc:
        raise ValueError("APIFY_INPUT_JSON must be valid JSON.") from exc
    client = ApifyClient(APIFY_TOKEN)
    run = client.actor(APIFY_ACTOR_ID).call(run_input=actor_input)
    dataset_id = run.get("defaultDatasetId")
    if not dataset_id:
        raise RuntimeError("The Actor run did not return a default dataset.")
    return list(client.dataset(dataset_id).iterate_items())
