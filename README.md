# CData Sync Exporter (with Tasks)

This project exports:
- Connections
- Jobs
- Tasks per Job

from a CData Sync instance using the REST API.

## Setup
1. Copy `.env.example` to `.env`
2. Fill in your CData Sync credentials
3. Install dependencies:
   python -m pip install -r requirements.txt

## Run
python main.py

Output:
exports/jobs_with_tasks.json
