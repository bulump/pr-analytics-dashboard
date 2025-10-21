"""
PR Analytics Dashboard
Flask web application for GitHub PR analytics with AI insights.
"""
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from src.connectors.github_connector import GitHubConnector
from src.agents.pr_analyst import PRAnalystAgent

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')


@app.route('/')
def index():
    """Render the main dashboard page."""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze a GitHub repository's PR metrics.

    Expects JSON: {"repo": "owner/repo", "days": 30}
    """
    try:
        data = request.get_json()
        repo_name = data.get('repo')
        days = int(data.get('days', 30))

        if not repo_name:
            return jsonify({'error': 'Repository name is required'}), 400

        # Fetch PR data from GitHub
        github = GitHubConnector()
        pr_data = github.get_pr_metrics(repo_name, days)

        if 'error' in pr_data:
            return jsonify({'error': pr_data['error']}), 400

        # Get AI analysis
        analyst = PRAnalystAgent()
        insights = analyst.analyze(pr_data)

        # Combine data and insights
        result = {
            'repository': pr_data['repository'],
            'period_days': pr_data['period_days'],
            'total_prs': pr_data['total_prs'],
            'metrics': pr_data['metrics'],
            'insights': insights,
            'pull_requests': pr_data['pull_requests'][:20]  # Limit to 20 for display
        }

        return jsonify(result)

    except ValueError as e:
        return jsonify({'error': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'github_token': 'configured' if os.getenv('GITHUB_TOKEN') else 'missing',
        'anthropic_key': 'configured' if os.getenv('ANTHROPIC_API_KEY') else 'missing'
    })


if __name__ == '__main__':
    # Check environment
    if not os.getenv('GITHUB_TOKEN'):
        print("⚠️  WARNING: GITHUB_TOKEN not set. Please configure .env file.")
    if not os.getenv('ANTHROPIC_API_KEY'):
        print("⚠️  WARNING: ANTHROPIC_API_KEY not set. Please configure .env file.")

    print("\n🚀 PR Analytics Dashboard starting...")
    print("📊 Navigate to: http://localhost:5002\n")

    app.run(host='0.0.0.0', port=5002, debug=True)
