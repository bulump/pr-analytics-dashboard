# 📊 PR Analytics Dashboard

AI-powered GitHub pull request analytics for engineering teams. Get actionable insights on PR review velocity, identify bottlenecks, and improve team productivity with Claude AI-powered analysis.

## 🎯 Overview

This tool helps Engineering Managers and team leads understand their PR review process through data-driven insights. It analyzes GitHub PR metrics and uses AI to generate actionable recommendations for sprint retrospectives and process improvements.

**Perfect for:**
- Sprint retrospective preparation
- Identifying PR review bottlenecks
- Understanding team velocity patterns
- Data-driven process improvements

## ✨ Features

- **📈 Key Metrics Dashboard**:
  - Average time to merge
  - Average time to first review
  - Merge rate
  - PR size distribution
  - Review activity patterns

- **🤖 AI-Powered Insights**:
  - Overall team health score (0-100)
  - Bottleneck identification
  - Process improvement recommendations
  - Sprint retro talking points
  - Positive pattern recognition

- **🎯 Actionable Output**:
  - Prioritized recommendations (high/medium/low)
  - Effort estimates for improvements
  - Expected benefits
  - Metrics to monitor

- **🌐 Clean Web Interface**:
  - Easy repository selection
  - Customizable time periods (1-90 days)
  - Beautiful visualizations
  - Mobile-responsive design

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- GitHub account with API token
- Anthropic API key

### Installation

```bash
# Clone the repository
git clone https://github.com/bulump/pr-analytics-dashboard.git
cd pr-analytics-dashboard

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your API keys
```

### Configuration

Get your API keys:

1. **GitHub Token**: https://github.com/settings/tokens
   - Create a Personal Access Token with `repo` scope

2. **Anthropic API Key**: https://console.anthropic.com/
   - Sign up and create an API key

Add them to `.env`:
```bash
GITHUB_TOKEN=your_github_token_here
ANTHROPIC_API_KEY=your_anthropic_key_here
```

### Usage

```bash
# Start the web server
python app.py
```

Then open your browser to: **http://localhost:5002**

Enter a repository (e.g., `facebook/react` or `bulump/db-security-scanner`) and click "Analyze Repository".

## 📖 How It Works

### Architecture

```
┌─────────────────────────────────────────┐
│      PR Analytics Dashboard             │
├─────────────────────────────────────────┤
│                                         │
│    ┌──────────────────────┐             │
│    │  GitHub Connector    │             │
│    │  (PyGithub)          │             │
│    └──────────┬───────────┘             │
│               │                         │
│    ┌──────────▼──────────┐              │
│    │  PR Data Collector  │              │
│    │  - Metrics          │              │
│    │  - Review times     │              │
│    │  - Author stats     │              │
│    └──────────┬──────────┘              │
│               │                         │
│    ┌──────────▼──────────┐              │
│    │  AI Analyst Agent   │              │
│    │  (Claude AI)        │              │
│    │  - Insights         │              │
│    │  - Recommendations  │              │
│    └──────────┬──────────┘              │
│               │                         │
│    ┌──────────▼──────────┐              │
│    │  Flask Dashboard    │              │
│    │  (Web UI)           │              │
│    └─────────────────────┘              │
└─────────────────────────────────────────┘
```

### What Gets Analyzed

For each PR in the time period:
- **Timing metrics**: Created, first review, merged
- **Review activity**: Number of reviews, reviewers
- **Code changes**: Lines added/deleted, files changed
- **Team patterns**: Author activity, reviewer workload

The AI agent then:
1. Identifies patterns and anomalies
2. Spots bottlenecks (slow reviews, overwhelmed reviewers)
3. Recognizes positive behaviors
4. Generates specific, actionable recommendations
5. Creates discussion points for retrospectives

## 🎓 Example Insights

The AI might identify:

**Bottlenecks:**
- "Review time spikes on Fridays - consider review rotation"
- "Large PRs (>500 lines) take 3x longer to merge"
- "One reviewer handling 60% of all reviews"

**Positive Patterns:**
- "PRs under 200 lines merged in <4 hours on average"
- "Strong review coverage - average 2.3 reviewers per PR"

**Recommendations:**
- **HIGH**: "Implement PR size guidelines (max 300 lines)" → Expected: 40% faster review time
- **MEDIUM**: "Rotate Friday reviews to early week" → Expected: More consistent velocity
- **LOW**: "Celebrate fast turnaround on small PRs" → Expected: Continued good behavior

## 🛠️ Tech Stack

- **Backend**: Python 3.8+ with Flask
- **GitHub Integration**: PyGithub
- **AI**: Anthropic Claude (claude-sonnet-4)
- **Frontend**: Vanilla JavaScript with modern CSS
- **Environment**: python-dotenv

## 📊 Use Cases

### Sprint Retrospectives
Run analysis at sprint end to get talking points:
- What slowed us down?
- What went well?
- What should we improve?

### Process Improvement
Track metrics over time:
- Are review times improving?
- Is workload balanced?
- Are we maintaining quality?

### Team Health Checks
Monthly or quarterly analysis:
- Is anyone overwhelmed?
- Are we burning out?
- Do we need more reviewers?

## 🔒 Privacy & Security

- **No data storage**: Analysis happens in real-time, nothing is persisted
- **API keys**: Stored locally in `.env` (never committed)
- **GitHub permissions**: Read-only access to PR data
- **Open source**: Full transparency on what data is accessed

## 🚧 Future Enhancements

- [ ] Jira integration for sprint correlation
- [ ] Historical trend tracking
- [ ] Slack notifications for insights
- [ ] Exportable reports (PDF/Markdown)
- [ ] Team comparison mode
- [ ] Custom metric thresholds

## 🤝 Contributing

This is a learning/portfolio project, but suggestions welcome! Feel free to open issues or submit PRs.

## 📝 License

MIT License - feel free to use and modify

## 👤 Author

**Chris Bielinski**
- Engineering Manager & AI Enthusiast
- 20+ years in technology leadership
- [LinkedIn](https://linkedin.com/in/cbielins)
- [GitHub](https://github.com/bulump)
- [Portfolio](https://bulump.github.io)

## 🙏 Acknowledgments

- Built with [Anthropic Claude](https://www.anthropic.com/)
- Inspired by real-world engineering management challenges
- Part of continuous learning journey into AI and agentic systems

---

*Helping engineering teams work smarter through data-driven insights and AI-powered analysis.*
