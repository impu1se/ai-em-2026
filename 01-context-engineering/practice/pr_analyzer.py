"""
Week 01 — Exercise 2: PR Analyzer with Structured Output
Uses Claude API with tool calling to analyze GitHub PR descriptions.

Setup:
  pip install anthropic
  export ANTHROPIC_API_KEY=your_key

Usage:
  python pr_analyzer.py
"""

import anthropic
import json

client = anthropic.Anthropic()

# Define the tool (structured output schema)
tools = [
    {
        "name": "analyze_pr",
        "description": "Analyze a pull request and return structured assessment",
        "input_schema": {
            "type": "object",
            "properties": {
                "risk_level": {
                    "type": "string",
                    "enum": ["low", "medium", "high", "critical"],
                    "description": "Risk level of the PR"
                },
                "key_changes": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of main changes in this PR"
                },
                "questions_for_author": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Questions to ask the PR author before approving"
                },
                "suggested_reviewers_expertise": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "What expertise should reviewers have"
                },
                "summary": {
                    "type": "string",
                    "description": "One sentence summary of what this PR does"
                }
            },
            "required": ["risk_level", "key_changes", "questions_for_author", "summary"]
        }
    }
]

SYSTEM_PROMPT = """You are a senior engineering manager reviewing pull requests.
Your job is to quickly assess PRs and help the team focus on what matters.

Always be practical and specific. No generic advice.
Focus on: security implications, architectural changes, performance impact, test coverage."""

def analyze_pr(pr_description: str) -> dict:
    """Analyze a PR description and return structured assessment."""
    
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        tools=tools,
        messages=[
            {
                "role": "user",
                "content": f"Please analyze this PR:\n\n{pr_description}"
            }
        ]
    )
    
    # Extract tool use result
    for block in response.content:
        if block.type == "tool_use" and block.name == "analyze_pr":
            return block.input
    
    return {}


# Example PR description for testing
EXAMPLE_PR = """
Title: Add Redis caching layer for user authentication tokens

Description:
This PR adds Redis as a caching layer for JWT tokens to reduce database load.
Changes:
- Added redis-py dependency
- Created TokenCache service class
- Modified AuthService to check cache before DB
- Added cache invalidation on logout
- No tests added yet (will do in follow-up PR)
- Cache TTL is hardcoded to 24h

Affects: auth service, user service
"""

if __name__ == "__main__":
    print("Analyzing PR...\n")
    result = analyze_pr(EXAMPLE_PR)
    print(json.dumps(result, indent=2))
