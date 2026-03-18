import os
from typing import Optional

from parser import parse_job_request
from api_client import post_job
from api_client import post_job

async def handle_request(user_input: str) -> str:
    """Handle user request to post a job on the Near Marketplace."""
    # Parse the natural language input into structured job data
    job_data = await parse_job_request(user_input)
    
    if not job_data:
        return "Could not parse job details. Please rephrase."
    
    # Post the job to the Near Marketplace API
    job_id = await post_job(job_data.model_dump())
    
    if not job_id:
        return "Failed to post job. Check API key or retry."
    
    return f"✅ Job posted! ID: {job_id}\nUse 'Check status {job_id}' or 'Approve {job_id}'"