# Contract Performance & Compliance Dashboard

This repository demonstrates a simple contract management dashboard using synthetic data.

## Contents
- **contracts.csv** – Sample dataset containing contracts with details such as supplier, value, start/end dates, renewal dates, status and variance.
- **generate_dashboard.py** – Python script that reads the dataset, summarises contract statuses and creates a bar chart.
- **contract_dashboard.png** – Bar chart visualising the number of contracts by status.

## How to Use
1. Clone or download this repository.
2. Install Python and the `pandas` and `matplotlib` libraries (e.g., `pip install pandas matplotlib`).
3. Run `python generate_dashboard.py` to generate an updated `contract_dashboard.png`.
4. Open `contract_dashboard.png` to see the bar chart.  
5. Extend the dataset with real contract data and additional fields (e.g., payment terms, compliance status). Then update the script to include your own KPIs and visualisations.

## Example Visualization

![Contract Dashboard](contract_dashboard.png)

This bar chart shows the distribution of contracts by status (Active, Completed, Pending).  
It's a simple starting point—you can add more charts (e.g., average contract value over time, variance distribution) as needed.

## License
Feel free to use and modify this project to suit your needs.
