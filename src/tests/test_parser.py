import pytest
from parser import parse_job_request
from models import JobInput

@pytest.mark.asyncio
async def test_parse_job_request_valid():
    """Test parsing a valid job request."""
    user_input = "Design a logo for my startup, budget $200, deadline next week"
    result = await parse_job_request(user_input)
    
    assert result is not None
    assert result.title == "Logo design"
    assert result.budget == 200.0
    assert result.deadline == "2025-04-05"
    
@pytest.mark.asyncio
async def test_parse_job_request_valid_with_description():
    """Test parsing a job request with description."""
    user_input = "I need a mobile app built, $500, by May 10"
    result = await parse_job_request(user_input)
    
    assert result is not None
    assert result.title == "Mobile app"
    assert result.budget == 500.0
    assert result.deadline == "2025-05-10"
    
@pytest.mark.asyncio
async def test_parse_job_request_invalid():
    """Test parsing an invalid job request."""
    user_input = "This is not a valid job request"
    result = await parse_job_request(user_input)
    
    assert result is None