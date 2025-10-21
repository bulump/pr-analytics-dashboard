"""
PR Analytics AI Agent
Analyzes GitHub PR metrics and provides actionable insights.
"""
import anthropic
import os
import json
from typing import Dict, Any


class PRAnalystAgent:
    """AI agent that analyzes PR metrics and generates insights."""

    def __init__(self, api_key: str = None):
        """Initialize the agent with Anthropic API key."""
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY must be set")
        self.client = anthropic.Anthropic(api_key=self.api_key)

    def analyze(self, pr_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze PR metrics and generate insights.

        Args:
            pr_data: Dictionary containing PR metrics from GitHubConnector

        Returns:
            Dictionary containing AI-generated insights and recommendations
        """
        prompt = f"""You are an expert Engineering Manager and DevOps analyst specializing in team productivity and PR review processes.

Analyze this GitHub pull request data and provide actionable insights for improving team productivity and review processes.

REPOSITORY: {pr_data.get('repository', 'Unknown')}
ANALYSIS PERIOD: Last {pr_data.get('period_days', 30)} days
TOTAL PRs: {pr_data.get('total_prs', 0)}

KEY METRICS:
{self._format_metrics(pr_data.get('metrics', {}))}

PR SAMPLES (showing patterns):
{self._format_pr_samples(pr_data.get('pull_requests', [])[:10])}

Please provide:
1. OVERALL HEALTH: Quick assessment of the team's PR process (1-2 sentences)
2. KEY INSIGHTS: 3-5 specific observations about bottlenecks, patterns, or concerns
3. POSITIVE PATTERNS: 2-3 things the team is doing well
4. RECOMMENDATIONS: 3-5 specific, actionable improvements for sprint retrospective discussion
5. METRICS TO WATCH: 2-3 metrics that need attention

Format as JSON:
{{
    "overall_health": "assessment",
    "health_score": 0-100,
    "insights": [
        {{
            "category": "bottleneck|process|quality|velocity",
            "finding": "specific observation",
            "impact": "why this matters",
            "severity": "critical|high|medium|low"
        }}
    ],
    "positive_patterns": [
        "pattern description"
    ],
    "recommendations": [
        {{
            "priority": "high|medium|low",
            "action": "specific recommendation",
            "expected_benefit": "what improvement to expect",
            "effort": "low|medium|high"
        }}
    ],
    "metrics_to_watch": [
        {{
            "metric": "metric name",
            "current_value": "value",
            "concern": "why to watch it"
        }}
    ],
    "retro_talking_points": [
        "discussion topic for sprint retrospective"
    ]
}}"""

        try:
            message = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=4096,
                messages=[{"role": "user", "content": prompt}]
            )

            response_text = message.content[0].text

            # Parse JSON response
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0].strip()
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0].strip()

            analysis = json.loads(response_text)
            return analysis

        except Exception as e:
            return {
                "error": str(e),
                "overall_health": "Unable to analyze - error occurred",
                "health_score": 0,
                "insights": [],
                "positive_patterns": [],
                "recommendations": [],
                "metrics_to_watch": [],
                "retro_talking_points": []
            }

    def _format_metrics(self, metrics: Dict[str, Any]) -> str:
        """Format metrics for display in prompt."""
        lines = []
        lines.append(f"  Average Time to Merge: {metrics.get('avg_merge_time_hours', 0):.1f} hours")
        lines.append(f"  Average Time to First Review: {metrics.get('avg_first_review_hours', 0):.1f} hours")
        lines.append(f"  Merge Rate: {metrics.get('merge_rate', 0)}%")
        lines.append(f"  Average Reviews per PR: {metrics.get('avg_reviews_per_pr', 0)}")
        lines.append(f"  Average PR Size: {metrics.get('avg_pr_size_lines', 0):.0f} lines changed")

        if metrics.get('most_active_reviewers'):
            lines.append("\n  Most Active Reviewers:")
            for reviewer, count in metrics['most_active_reviewers'][:5]:
                lines.append(f"    - {reviewer}: {count} reviews")

        return "\n".join(lines)

    def _format_pr_samples(self, prs: list) -> str:
        """Format PR samples for analysis."""
        if not prs:
            return "  No PRs available"

        lines = []
        for pr in prs[:5]:  # Show top 5 as samples
            lines.append(f"\n  PR #{pr['number']}: {pr['title'][:60]}")
            lines.append(f"    Author: {pr['author']}")
            lines.append(f"    Time to merge: {pr.get('time_to_merge_hours', 0):.1f}h")
            lines.append(f"    Reviews: {pr.get('review_count', 0)}")
            if pr.get('first_review_hours'):
                lines.append(f"    First review: {pr['first_review_hours']:.1f}h")
            lines.append(f"    Size: {pr.get('additions', 0) + pr.get('deletions', 0)} lines")

        return "\n".join(lines)
