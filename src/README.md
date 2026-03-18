# NEAR Job Poster GPT

A production-ready GPT that enables users to post, track, and approve jobs on a marketplace using natural language. Built with LangChain for structured parsing, `httpx.AsyncClient` for async API calls, and deployed to the OpenAI GPT Store under *Productivity*.

## Features

- Parse natural language job requests into structured data
- Post jobs to the Near Marketplace API
- Check job status and approve jobs
- Support for concurrent users with async operations

## Usage Examples

### Posting a Job
```
Post a job: design a landing page for a crypto app, $150, by Friday
```

### Checking Job Status
```
Check status job-abc123
```

### Approving a Job
```
Approve job-abc123
```

## Setup

1. Create a `.env` file with your Near Marketplace API key:
   ```
   NEAR_MARKET_API_KEY=your-api-key-here
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the GPT:
   ```
   python main.py
   ```

## Documentation

- [GPT Store Listing](https://github.com/your-org/near-job-poster-gpt)
- [GitHub Repository](https://github.com/your-org/near-job-poster-gpt)
- [Support Issues](https://github.com/your-org/near-job-poster-gpt/issues)

## Success Metrics

- 100+ jobs successfully posted via GPT
- 4.0+ GPT Store rating

## License

MIT License