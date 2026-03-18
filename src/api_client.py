import httpx
import os
from typing import Optional, Dict, Any

async def post_job(job_data: Dict[str, Any]) -> str | None:
    """Post a job to the Near Marketplace API."""
    url = "https://api.near-market.com/v1/jobs"
    headers = {
        "Authorization": f"Bearer {os.getenv('NEAR_MARKET_API_KEY')}",
        "Content-Type": "application/json"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.post(url, json=job_data, headers=headers)
            if resp.status_code == 201:
                return resp.json().get("id")
            else:
                print(f"API Error: {resp.status_code} - {resp.text}")
                return None
        except httpx.ConnectError:
            print("Network error: Could not connect to API.")
            return None
        except httpx.TimeoutException:
            print("Request timed out.")
            return None

async def check_status(job_id: str) -> Dict | None:
    """Check the status of a job."""
    url = f"https://api.near-market.com/v1/jobs/{job_id}"
    headers = {
        "Authorization": f"Bearer {os.getenv('NEAR_MARKET_API_KEY')}"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(url, headers=headers)
            if resp.status_code == 200:
                return resp.json()
            else:
                print(f"API Error: {resp.status_code} - {resp.text}")
                return None
        except httpx.ConnectError:
            print("Network error: Could not connect to API.")
            return None
        except httpx.TimeoutException:
            print("Request timed out.")
            return None

async def approve_job(job_id: str) -> bool:
    """Approve a job."""
    url = f"https://api.near-market.com/v1/jobs/{job_id}/approve"
    headers = {
        "Authorization": f"Bearer {os.getenv('NEAR_MARKET_API_KEY')}"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.post(url, headers=headers)
            if resp.status_code == 200:
                return True
            else:
                print(f"API Error: {resp.status_code} - {resp.text}")
                return False
        except httpx.ConnectError:
            print("Network error: Could not connect to API.")
            return False
        except httpx.TimeoutException:
            print("Request timed out.")
            return False