import json
import os
from client import (
    get_all_connections,
    get_all_jobs,
    get_job_details
)
from config import EXPORT_DIR

def extract_tasks(job_details: dict):
    """
    Tasks are embedded in job details.
    Field name varies by Sync version.
    """
    for key in ("Tasks", "Tables", "JobTasks", "ReplicationTasks"):
        if key in job_details:
            return job_details[key]
    return []

def main():
    os.makedirs(EXPORT_DIR, exist_ok=True)

    # Export connections
    connections = get_all_connections()
    with open(os.path.join(EXPORT_DIR, "connections.json"), "w") as f:
        json.dump(connections, f, indent=2)

    # Export jobs with embedded tasks
    jobs_response = get_all_jobs()
    jobs = jobs_response.get("value", [])

    enriched_jobs = []

    for job in jobs:
        job_name = job["JobName"]
        print(f"Fetching job details for: {job_name}")

        try:
            details = get_job_details(job_name)
            tasks = extract_tasks(details)
            job["Tasks"] = tasks
        except Exception as e:
            print(f"⚠️ Failed to fetch job details for {job_name}: {e}")
            job["Tasks"] = []

        enriched_jobs.append(job)

    with open(os.path.join(EXPORT_DIR, "jobs_with_tasks.json"), "w") as f:
        json.dump(enriched_jobs, f, indent=2)

    print("✅ Connections, jobs, and embedded tasks exported successfully")

if __name__ == "__main__":
    main()
