import requests
from config import BASE_URL, AUTH, HEADERS

def get_all_connections():
    response = requests.get(
        f"{BASE_URL}/connections",
        auth=AUTH,
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()

def get_all_jobs():
    response = requests.get(
        f"{BASE_URL}/jobs",
        auth=AUTH,
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()

def get_job_details(job_name: str):
    """
    Fetch full job definition (includes tasks)
    """
    url = f"{BASE_URL}/jobs('{job_name}')"
    response = requests.get(url, auth=AUTH, headers=HEADERS)
    response.raise_for_status()
    return response.json()
