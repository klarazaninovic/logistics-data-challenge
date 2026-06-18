import pandas as pd
import glob
from collections import deque

start = 'Los Angeles'
end = 'Doncaster'

csv_file = glob.glob('data/shipments_*.csv')

list_table = []

for file in csv_file:
    df = pd.read_csv(file)
    list_table.append(df)

all_shipments = pd.concat(list_table, ignore_index=True)
unique_routes = all_shipments[['Origin', 'Destination']].drop_duplicates()

graph = {}

for index, row in unique_routes.iterrows():
    origin = row['Origin']
    destination = row['Destination']

    if origin not in graph:
        graph[origin] = set()

    graph[origin].add(destination)

queue = deque([[start]])

visited = set([start])

found_route = None

while queue:
    path = queue.popleft()

    location = path[-1]

    if location == end:
        found_route = path
        break

    for neighbor in graph.get(location, []):
        if neighbor not in visited:
            visited.add(neighbor)

            new_path = list(path) + [neighbor]
            queue.append(new_path)


if found_route:
    print(f"Route from {start} to {end}:")
    print(" -> ".join(found_route))
else:
    print(f"Route has not been found")