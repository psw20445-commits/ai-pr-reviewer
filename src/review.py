import os
import sys
import json
import urllib.request
import urllib.error

def post_github_comment(api_url, token, body):
    payload = {"body": body}
    req = urllib.request.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"token {token}",
            "Content-Type": "application/json",
            "Accept": "application/vnd.github.v3+json"
        },
        method="POST"
    )
    try:
        with urllib.request.urlopen(req) as res:
            print("Successfully posted review comment to GitHub.")
    except urllib.error.HTTPError as e:
        print(f"Failed to post comment to GitHub: {e.code} - {e.read().decode('utf-8')}")
        sys.exit(1)

def get_pr_diff(diff_url, token):
    req = urllib.request.Request(
        diff_url,
        headers={
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3.diff"
        }
    )
    try:
        with urllib.request.urlopen(req) as res:
            return res.read().decode("utf-8")
    except Exception as e:
        print(f"Failed to fetch PR diff: {e}")
        sys.exit(1)

def call_openai_review(api_key, model, diff):
    url = "https://api.openai.com/v1/chat/completions"
    prompt = (
        "You are an expert open-source maintainer and code reviewer.\n"
        "Analyze the following code change diff. Review it for bugs, structural design issues, "
        "security vulnerabilities, and optimization opportunities. Be constructive, precise, and polite.\n\n"
        f"--- Pull Request Diff ---\n{diff}\n"
    )
    
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a professional software engineer reviewing a pull request diff."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }
    
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        },
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as res:
            response_data = json.loads(res.read().decode("utf-8"))
            return response_data["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        print(f"OpenAI API HTTP error ({e.code}): {e.reason} - {e.read().decode('utf-8')}")
        sys.exit(1)
    except Exception as e:
        print(f"OpenAI connection or request failed: {e}")
        sys.exit(1)

def main():
    print("Initializing AI PR Reviewer...")
    
    # Check Inputs from GitHub Action environment
    # Action inputs are prefix with INPUT_
    openai_key = os.getenv("INPUT_OPENAI_API_KEY")
    github_token = os.getenv("INPUT_GITHUB_TOKEN")
    model = os.getenv("INPUT_OPENAI_MODEL", "gpt-4o-mini")
    
    event_path = os.getenv("GITHUB_EVENT_PATH")
    
    if not openai_key:
        print("Missing INPUT_OPENAI_API_KEY. Exiting.")
        sys.exit(1)
    if not github_token:
        print("Missing INPUT_GITHUB_TOKEN. Exiting.")
        sys.exit(1)
    if not event_path:
        print("Missing GITHUB_EVENT_PATH (not running inside GitHub Action). Exiting.")
        sys.exit(1)
        
    with open(event_path, "r", encoding="utf-8") as f:
        event_data = json.load(f)
        
    pr_data = event_data.get("pull_request")
    if not pr_data:
        print("This action is only supported for 'pull_request' events. Exiting.")
        sys.exit(0)
        
    diff_url = pr_data.get("diff_url")
    comments_url = pr_data.get("comments_url")
    
    print(f"Fetching PR Diff from: {diff_url}")
    diff = get_pr_diff(diff_url, github_token)
    
    # Cap diff size to avoid hitting context limits
    if len(diff) > 25000:
        diff = diff[:25000] + "\n\n... [Diff truncated due to size limits] ..."
        
    print(f"Requesting OpenAI analysis using {model}...")
    review_comments = call_openai_review(openai_key, model, diff)
    
    header = "## 🤖 AI Pull Request Reviewer\n\n"
    full_comment = header + review_comments
    
    print("Posting review comment...")
    post_github_comment(comments_url, github_token, full_comment)
    
    print("AI PR Reviewer finished successfully.")

if __name__ == "__main__":
    main()
