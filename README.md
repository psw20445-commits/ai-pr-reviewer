# 🤖 AI PR Reviewer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Marketplace](https://img.shields.io/badge/GitHub-Marketplace-green)](https://github.com/marketplace)
[![Docker](https://img.shields.io/badge/Docker-Supported-blue)](https://www.docker.com/)

An open-source GitHub Action that automatically reviews code changes in Pull Requests using the OpenAI API. It analyzes the PR diff, highlights potential bugs, suggests optimizations, and writes constructive review comments directly to the PR.

---

## 🚀 Features

- **Automated Diff Analysis**: Captures PR diffs automatically.
- **Smart Code Suggestions**: Identifies security vulnerabilities, logic issues, and performance bottlenecks.
- **Constructive Comments**: Posts direct comments on the PR, helping maintainers save review time.
- **Customizable LLM**: Supports choosing any OpenAI Chat Completion model (e.g. `gpt-4o`, `gpt-4o-mini`).

---

## 🛠️ Usage

To integrate the AI PR Reviewer into your repository, create a workflow file (e.g. `.github/workflows/ai_review.yml`) in your project:

```yaml
name: AI PR Reviewer

on:
  pull_request:
    types: [opened, synchronize]

jobs:
  ai-review:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Run AI Reviewer
        uses: psw20445-commits/ai-pr-reviewer@main
        with:
          openai_api_key: ${{ secrets.OPENAI_API_KEY }}
          github_token: ${{ secrets.GITHUB_TOKEN }}
          openai_model: 'gpt-4o-mini' # Optional, defaults to gpt-4o-mini
```

### Required Secrets

- `OPENAI_API_KEY`: Your OpenAI API key. Add this under **Settings > Secrets and variables > Actions** in your repository.
- `GITHUB_TOKEN`: Automatically provided by GitHub Actions (used to post comments).

---

## ⚙️ Configuration

| Input | Description | Required | Default |
| :--- | :--- | :---: | :--- |
| `openai_api_key` | Your OpenAI API key | **Yes** | N/A |
| `github_token` | Repository GITHUB_TOKEN | **Yes** | `${{ github.token }}` |
| `openai_model` | The OpenAI Chat model to use | No | `gpt-4o-mini` |

---

## 🤝 Contributing

We welcome contributions to improve this automation Action! Please read [CONTRIBUTING.md](file:///c:/Users/psw20/Downloads/ai-pr-reviewer/CONTRIBUTING.md) for local setup instructions and contribution guidelines.

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
