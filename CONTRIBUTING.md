# Contributing to AI PR Reviewer

Thank you for helping us improve the AI PR Reviewer! Contributions are always welcome.

## Guidelines

### 1. Opening Issues
- Report bugs or suggest features using GitHub Issues.
- Provide clear steps to reproduce bug reports.

### 2. Submitting Pull Requests
- Fork the repository and work on a feature branch.
- Keep changes focused and clear.
- Ensure your code is clean and simple.
- Test your changes using a mock GitHub Actions event file or by running `python src/review.py` locally with environment variables.

### Local Development Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/psw20445-commits/ai-pr-reviewer.git
   cd ai-pr-reviewer
   ```
2. Create a mock event file `event.json`:
   ```json
   {
     "pull_request": {
       "diff_url": "https://github.com/octocat/Spoon-Knife/pull/1.diff",
       "comments_url": "https://api.github.com/repos/octocat/Spoon-Knife/issues/1/comments"
     }
   }
   ```
3. Run the python script locally:
   ```bash
   export INPUT_OPENAI_API_KEY="your-openai-api-key"
   export INPUT_GITHUB_TOKEN="your-github-token"
   export GITHUB_EVENT_PATH="event.json"
   python src/review.py
   ```
