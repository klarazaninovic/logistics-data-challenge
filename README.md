# Logistics Data Engineering Challenge: Shipment Analysis & Routing
Data engineering entry task

**Author:** Klara Zaninović  
**Project Overview:** This repository contains the solution for the Data Engineering entry task. The project focuses on processing a large-scale logistics dataset, standardizing multi-currency costs, visualizing trade volumes, and implementing a routing algorithm.

## Repository Structure
* `shipments.ipynb` - Jupyter Notebook containing data ingestion, cleaning, currency normalization, and trend visualization.
* `route_shipment.py` - Python script that uses a Breadth-First Search (BFS) algorithm to determine the optimal shipping route from Los Angeles to Doncaster.
* `us_shipments_chart.png` - Generated visualization of monthly US Inbound vs. Outbound traffic.

## How to Run the Project
1. Clone the repository: `git clone https://github.com/klarazaninovic/logistics-data-challenge.git`
2. Create a folder named `data/` in the root directory and place the shipment CSV files inside it.
3. Install required libraries: `pip install pandas matplotlib`
4. Run the notebook or the routing script (`python route_shipment.py`).

## Key Methodology
* **Currency Normalization:** Identified the exact timeframe of the dataset (2010–2015), sourced historical conversion rates, and unified domestic/international costs into USD.
* **Routing Algorithm:** Used a graph-based BFS approach to ensure the path with the fewest transfers (shortest hop-count) between cities is discovered purely from the data.

## Visual Trends
![US Shipments](us_shipments_chart.png)
