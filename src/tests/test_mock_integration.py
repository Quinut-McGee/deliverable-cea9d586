import pytest
import httpx
from unittest.mock import AsyncMock, patch
from main import handle_request
from parser import parse_job_request
from api_client import post_job

@pytest.mark.asyncio
async def test_complete_flow_valid():
    """Test the complete flow with valid input."""
    # Mock the parser to return valid job data
    with patch.object(parse_job_request, "__call__", new_callable=AsyncMock) as mock_parse:
        mock_parse.return_value = {
            "title": "Test job",
            "description": "Test description",
            "budget": 100.0,
            "deadline": "2025-04-05"
        }
        
        # Mock the API client to return a job ID
        with patch.object(post_job, "__call__", new_callable=AsyncMock) as mock_post:
            mock_post.return_value = "job-abc123"
            
            # Test the complete flow
            result = await handle_request("Design a logo for my startup, budget $200, deadline next week")
            
            assert "✅ Job posted! ID: job-abc123" in result
            assert "Check status job-abc123" in result
            assert "Approve job-abc123" in result
            
            # Verify the mocks were called
            mock_parse.assert_called_once()
            mock_post.assert_called_once()
            
@pytest.mark.asyncio
async def test_complete_flow_parse_failure():
    """Test the complete flow when parsing fails."""
    # Mock the parser to return None
    with patch.object(parse_job_request, "__call__", new_callable=AsyncMock) as mock_parse:
        mock_parse.return_value = None
        
        # Test the complete flow
        result = await handle_request("Design a logo for my startup, budget $200, deadline next week")
        
        assert "Could not parse job details. Please rephrase." in result
        
        # Verify the parser was called but the API client was not
        mock_parse.assert_called_once()
        
@pytest.mark.asyncio
async def test_complete_flow_post_failure():
    """Test the complete flow when posting fails."""
    # Mock the parser to return valid job data
    with patch.object(parse_job_request, "__call__", new_callable=AsyncMock) as mock_parse:
        mock_parse.return_value = {
            "title": "Test job",
            "description": "Test description",
            "budget": 100.0,
            "deadline": "2025-04-05"
        }
        
        # Mock the API client to return None
        with patch.object(post_job, "__call__", new_callable=AsyncMock) as mock_post:
            mock_post.return_value = None
            
            # Test the complete flow
            result = await handle_request("Design a logo for my startup, budget $200, deadline next week")
            
            assert "Failed to post job. Check API key or retry." in result
            
            # Verify the parser was called and the API client was called
            mock_parse.assert_called_once()
            mock_post.assert_called_once()