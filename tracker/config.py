"""Sources and keyword topics. Edit this file to change what gets tracked."""

import re

# Each source:
#   name           shown in the digest
#   url            RSS 2.0 or Atom feed
#   max_items      most items kept per run (best keyword matches first)
#   require_topic  keep only items that match at least one topic below, best matches first
#                  (otherwise keep the feed's own newest-first order)
#   window         only look at the newest N entries (for blogs that ship their whole archive)
SOURCES = [
    {"name": "arXiv cs.AI", "url": "https://rss.arxiv.org/rss/cs.AI", "max_items": 10, "require_topic": True},
    {"name": "arXiv cs.CL", "url": "https://rss.arxiv.org/rss/cs.CL", "max_items": 10, "require_topic": True},
    {"name": "arXiv cs.LG", "url": "https://rss.arxiv.org/rss/cs.LG", "max_items": 8, "require_topic": True},
    {"name": "Hugging Face Blog", "url": "https://huggingface.co/blog/feed.xml", "max_items": 8, "require_topic": False, "window": 20},
    {"name": "Hacker News (100+ points)", "url": "https://hnrss.org/frontpage?points=100", "max_items": 10, "require_topic": True},
    {"name": "GitHub Trending (Python)", "url": "https://mshibanami.github.io/GitHubTrendingRSS/daily/python.xml", "max_items": 10, "require_topic": True},
    {"name": "OpenAI News", "url": "https://openai.com/news/rss.xml", "max_items": 5, "require_topic": False, "window": 20},
    {"name": "Google AI Blog", "url": "https://blog.google/technology/ai/rss/", "max_items": 5, "require_topic": False, "window": 20},
]

# Topic label -> regex (case-insensitive). Used for filtering, ranking and trend counts.
TOPICS = {
    "LLMs": r"\bLLMs?\b|large language model|\bGPT|\bclaude\b|\bgemini\b",
    "Agents": r"\bagent(s|ic)?\b|tool[- ]use|function calling|\bMCP\b",
    "RAG": r"\bRAG\b|retrieval[- ]augmented|vector (db|database|search)|embedding",
    "Evals": r"\bevals?\b|evaluation|benchmark|leaderboard",
    "Reasoning": r"\breasoning\b|chain[- ]of[- ]thought|test[- ]time compute",
    "Multimodal": r"multimodal|vision[- ]language|\bVLMs?\b|text[- ]to[- ](image|video|speech)|diffusion",
    "Fine-tuning": r"fine[- ]?tun|\bLoRA\b|\bRLHF\b|\bDPO\b|reinforcement learning",
    "Open models": r"open[- ](source|weights?)|\bllama\b|\bmistral\b|\bqwen\b|\bdeepseek\b|\bgemma\b",
    "Safety": r"\bsafety\b|alignment|jailbreak|red[- ]team|interpretab",
    "Coding": r"\bcoding\b|code generation|software engineering|copilot|\bSWE",
    "Efficiency": r"quantiz|distill|inference|\bMoE\b|mixture[- ]of[- ]experts|\bGPU",
    "Robotics": r"\brobot|embodied",
}

TOPIC_PATTERNS = {label: re.compile(rx, re.IGNORECASE) for label, rx in TOPICS.items()}

USER_AGENT = "AI-TrendTracker/1.0 (daily RSS digest)"
TIMEOUT_SECONDS = 20
TAG_TEXT_CHARS = 600   # only the first N chars of a summary are used for topic tagging
RECENT_DIGESTS_IN_README = 7
TREND_WEEKS = 6
