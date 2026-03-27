# Multiprocessing with multiple cities for a single search.
from concurrent.futures import ThreadPoolExecutor
import craigslistscraper as cs
import time
import json

category = "sof"  # software/qa/dba/etc
query = "(software | engineer | developer) -camp -intern -technician -security -cyber"
cities = [
    "sfbay",
    "newyork",
    "washingtondc",
    "seattle",
    "dallas",
    "sandiego",
    "chicago",
    "boston",
    "atlanta",
    "denver",
    "phoenix",
    "austin",
    "newjersey",
    "raleigh",
    "losangeles",
]

delay = 1.0  # Time to delay between each request (in seconds)
max_workers = 2  # Max threads

# Define the list of searches (lazily!)
searches = []
for city in cities:
    searches.append(cs.Search(query=query, city=city, category=category))

# Define the filters
filters = {
    "postedToday": 0,
}


def worker_thread(search: cs.Search) -> None:
    """The function that will do work (including fetching) for each search."""
    status = search.fetch(params=filters)  # Fetch the html data.
    if status != 200:
        print(f"Unable to fetch search at city {search.city} with status <{status}>.")
        return

    if len(search.ads) > 0:
        data = search.to_dict()
        print(f"Number of posts found at {search.city}: {len(search.ads)}")
        print(json.dumps(data, indent=4))


with ThreadPoolExecutor(max_workers=max_workers) as executor:
    for search in searches:
        executor.submit(worker_thread, search=search)

        if delay > 0:
            time.sleep(delay)
