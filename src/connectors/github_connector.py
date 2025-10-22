"""
GitHub API Connector
Fetches pull request data and metrics from GitHub repositories.
"""
from github import Github
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Any
import os


class GitHubConnector:
    """Connects to GitHub API and retrieves PR analytics data."""

    def __init__(self, token: str = None):
        """Initialize GitHub connector with API token."""
        self.token = token or os.getenv('GITHUB_TOKEN')
        if not self.token:
            raise ValueError("GITHUB_TOKEN must be set")
        self.client = Github(self.token)

    def get_pr_metrics(self, repo_name: str, days: int = 30) -> Dict[str, Any]:
        """
        Fetch PR metrics for a repository.

        Args:
            repo_name: Full repository name (e.g., 'owner/repo')
            days: Number of days to look back (default: 30)

        Returns:
            Dictionary containing PR metrics and raw data
        """
        try:
            repo = self.client.get_repo(repo_name)
            cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)

            # Fetch all PRs (open and closed) from the last N days
            pulls = repo.get_pulls(state='all', sort='updated', direction='desc')

            pr_data = []
            for pr in pulls:
                if pr.updated_at < cutoff_date:
                    break

                # Only analyze PRs that were created within our timeframe
                if pr.created_at < cutoff_date:
                    continue

                # Calculate time metrics
                created_at = pr.created_at
                closed_at = pr.closed_at or datetime.now(timezone.utc)

                # Get first review time if available
                reviews = list(pr.get_reviews())
                first_review_time = None
                if reviews:
                    first_review = min(reviews, key=lambda r: r.submitted_at)
                    first_review_time = (first_review.submitted_at - created_at).total_seconds() / 3600

                # Time to merge (hours)
                time_to_merge = (closed_at - created_at).total_seconds() / 3600

                # Get reviewers
                reviewers = list(set([r.user.login for r in reviews if r.user]))

                pr_info = {
                    'number': pr.number,
                    'title': pr.title,
                    'author': pr.user.login if pr.user else 'Unknown',
                    'created_at': created_at.isoformat(),
                    'closed_at': closed_at.isoformat() if pr.closed_at else None,
                    'merged': pr.merged,
                    'time_to_merge_hours': round(time_to_merge, 2),
                    'first_review_hours': round(first_review_time, 2) if first_review_time else None,
                    'review_count': len(reviews),
                    'reviewers': reviewers,
                    'comments': pr.comments,
                    'commits': pr.commits,
                    'additions': pr.additions,
                    'deletions': pr.deletions,
                    'changed_files': pr.changed_files
                }
                pr_data.append(pr_info)

            # Calculate aggregate metrics
            metrics = self._calculate_metrics(pr_data)

            return {
                'repository': repo_name,
                'period_days': days,
                'total_prs': len(pr_data),
                'metrics': metrics,
                'pull_requests': pr_data
            }

        except Exception as e:
            return {
                'error': str(e),
                'repository': repo_name,
                'total_prs': 0,
                'metrics': {},
                'pull_requests': []
            }

    def _calculate_metrics(self, pr_data: List[Dict]) -> Dict[str, Any]:
        """Calculate aggregate metrics from PR data."""
        if not pr_data:
            return {}

        merged_prs = [pr for pr in pr_data if pr['merged']]

        # Average time to merge
        merge_times = [pr['time_to_merge_hours'] for pr in merged_prs if pr['time_to_merge_hours']]
        avg_merge_time = sum(merge_times) / len(merge_times) if merge_times else 0

        # Average time to first review
        review_times = [pr['first_review_hours'] for pr in pr_data if pr['first_review_hours']]
        avg_review_time = sum(review_times) / len(review_times) if review_times else 0

        # Get all reviewers and their activity
        reviewer_stats = {}
        for pr in pr_data:
            for reviewer in pr['reviewers']:
                if reviewer not in reviewer_stats:
                    reviewer_stats[reviewer] = 0
                reviewer_stats[reviewer] += 1

        # Get all authors and their PR counts
        author_stats = {}
        for pr in pr_data:
            author = pr['author']
            if author not in author_stats:
                author_stats[author] = {'total': 0, 'merged': 0}
            author_stats[author]['total'] += 1
            if pr['merged']:
                author_stats[author]['merged'] += 1

        # Average PR size (lines changed)
        total_changes = [pr['additions'] + pr['deletions'] for pr in pr_data]
        avg_pr_size = sum(total_changes) / len(total_changes) if total_changes else 0

        return {
            'avg_merge_time_hours': round(avg_merge_time, 2),
            'avg_first_review_hours': round(avg_review_time, 2),
            'merge_rate': round(len(merged_prs) / len(pr_data) * 100, 1) if pr_data else 0,
            'avg_reviews_per_pr': round(sum(pr['review_count'] for pr in pr_data) / len(pr_data), 1),
            'avg_pr_size_lines': round(avg_pr_size, 0),
            'most_active_reviewers': sorted(reviewer_stats.items(), key=lambda x: x[1], reverse=True)[:5],
            'author_stats': author_stats
        }
