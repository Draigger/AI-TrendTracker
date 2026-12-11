"""Sources, topics and entities. Edit this file to change what gets tracked."""

import re

# Each source:
#   name           shown in the digest
#   url            RSS 2.0 or Atom feed
#   max_items      most items kept per run
#   require_topic  keep only items that match at least one topic below, best matches first
#                  (otherwise keep the feed's own newest-first order)
#   window         only look at the newest N entries (for blogs that ship their whole archive)
#   weight         how much an item from this source counts toward the daily Top 5
SOURCES = [
    {"name": "arXiv cs.AI", "url": "https://rss.arxiv.org/rss/cs.AI", "max_items": 10, "require_topic": True, "weight": 1.0},
    {"name": "arXiv cs.CL", "url": "https://rss.arxiv.org/rss/cs.CL", "max_items": 10, "require_topic": True, "weight": 1.0},
    {"name": "arXiv cs.LG", "url": "https://rss.arxiv.org/rss/cs.LG", "max_items": 8, "require_topic": True, "weight": 1.0},
    {"name": "Hugging Face Blog", "url": "https://huggingface.co/blog/feed.xml", "max_items": 8, "require_topic": False, "window": 20, "weight": 1.5},
    {"name": "Hacker News", "url": "https://hnrss.org/frontpage?points=100", "max_items": 10, "require_topic": True, "weight": 1.2},
    {"name": "GitHub Trending", "url": "https://mshibanami.github.io/GitHubTrendingRSS/daily/python.xml", "max_items": 10, "require_topic": True, "weight": 1.2},
    {"name": "OpenAI News", "url": "https://openai.com/news/rss.xml", "max_items": 5, "require_topic": False, "window": 20, "weight": 2.0},
    {"name": "Google AI Blog", "url": "https://blog.google/technology/ai/rss/", "max_items": 5, "require_topic": False, "window": 20, "weight": 1.8},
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

# Labs and model families -> regex. Counted for "Most mentioned this week".
ENTITIES = {
    "OpenAI": r"\bopenai\b|\bGPT[- ]?\d|\bchatgpt\b|\bcodex\b|\bsora\b",
    "Anthropic": r"\banthropic\b|\bclaude\b",
    "Google": r"\bgoogle\b|\bgemini\b|\bgemma\b|\bdeepmind\b",
    "Meta": r"\bmeta\b|\bllama\b",
    "Mistral": r"\bmistral\b|\bmixtral\b",
    "Qwen": r"\bqwen\b|\balibaba\b",
    "DeepSeek": r"\bdeepseek\b",
    "NVIDIA": r"\bnvidia\b|\bnemotron\b|\bcuda\b",
    "Microsoft": r"\bmicrosoft\b|\bphi-\d|\bcopilot\b",
    "xAI": r"\bxai\b|\bgrok\b",
    "Hugging Face": r"hugging ?face|\btransformers library\b",
}

TOPIC_PATTERNS = {label: re.compile(rx, re.IGNORECASE) for label, rx in TOPICS.items()}
ENTITY_PATTERNS = {label: re.compile(rx, re.IGNORECASE) for label, rx in ENTITIES.items()}
SOURCE_WEIGHTS = {s["name"]: s.get("weight", 1.0) for s in SOURCES}

USER_AGENT = "AI-TrendTracker/2.0 (daily RSS digest)"
TIMEOUT_SECONDS = 20
TAG_TEXT_CHARS = 600          # only the first N chars of a summary are used for tagging
TOP_N = 5                     # items in "Top today"
TOP_PER_SOURCE = 2            # keep Top 5 diverse
RECENT_DIGESTS_IN_README = 7
TREND_DAYS = 30               # window for the trend line chart
HEATMAP_WEEKS = 12

# Optional AI summary. Set the GEMINI_API_KEY secret to enable it; GEMINI_MODEL overrides the model.
GEMINI_MODEL_DEFAULT = "gemini-3.6-flash"
GEMINI_TIMEOUT_SECONDS = 30
