import pytest
import httpx
from unittest.mock import AsyncMock, patch
from api_client import post_job, check_status, approve_job

@pytest.mark.asyncio
async def test_post_job_valid():
    """Test posting a job with valid data."""
    with patch.object(httpx.AsyncClient, "post", new_callable=AsyncMock) as mock_post:
        # Mock successful response
        mock_response = AsyncMock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "job-abc123"}
        mock_post.return_value = mock_response
        
        # Test the function
        result = await post_job({"title": "Test job", "description": "Test", "budget": 100.0, "deadline": "2025-04-05"})
        
        assert result == "job-abc123"
        
@pytest.mark.asyncio
async def test_post_job_invalid_api_key():
    """Test posting a job with invalid API key."""
    with patch.object(httpx.AsyncClient, "post", new_callable=AsyncMock) as mock_post:
        # Mock error response
        mock_response = AsyncMock()
        mock_response.status_code = 401
        mock_response.text = "Invalid API key"
        mock_post.return_value = mock_response
        
        # Test the function
        result = await post_job({"title": "Test job", "description": "Test", "budget": 100.0, "deadline": "2025-04-05"})
        
        assert result is None
        
@pytest.mark.asyncio
async def test_check_status_valid():
    """Test checking job status with valid job ID."""
    with patch.object(httpx.AsyncClient, "get", new_callable=AsyncMock) as mock_get:
        # Mock successful response
        mock_response = AsyncMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"id": "job-abc123", "status": "pending"}
        mock_get.return_value = mock_response
        
        # Test the function
        result = await check_status("job-abc123")
        
        assert result is not None
        assert result["id"] == "job-abc123"
        assert result["status"] == "pending"
        
@pytest.mark.asyncio
async def test_check_status_invalid():
    """Test checking job status with invalid job ID."""
    with patch.object(httpx.AsyncClient, "get", new_callable=AsyncMock) as mock_get:
        # Mock error response
        mock_response = AsyncMock()
        mock_response.status_code = 404
        mock_response.text = "Job not found"
        mock_get.return_value = mock_response
        
        # Test the function
        result = await check_status("job-abc123")
        
        assert result is None
        
@pytest.mark.asyncio
async def test_approve_job_valid():
    """Test approving a job with valid job ID."""
    with patch.object(httpx.AsyncClient, "post", new_callable=AsyncMock) as mock_post:
        # Mock successful response
        mock_response = AsyncMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"approved": True}
        mock_post.return_value = mock_response
        
        # Test the function
        result = await approve_job("job-abc123")
        
        assert result is True
        
@pytest.mark.asyncio
async def test_approve_job_invalid():
    """Test approving a job with invalid job ID."""
    with patch.object(httpx.AsyncClient, "post", new_callable=AsyncMock) as mock_post:
        # Mock error response
        mock_response = AsyncMock()
        mock_response.status_code = 404
        mock_response.text = "Job not found"
        mock_post.return_value = mock_response
        
        # Test the function
        result = await approve_job("job-abc123")
        
        assert result is False