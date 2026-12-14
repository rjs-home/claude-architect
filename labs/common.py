import os, sys
try:
    from dotenv import load_dotenv; load_dotenv()
except ImportError:
    pass
import anthropic
MODEL = os.getenv("LAB_MODEL", "claude-haiku-5-5")  # cheapest tier; override with LAB_MODEL
MAX_TOKENS = 500                                     # hard cost cap per call
if not os.getenv("ANTHROPIC_API_KEY"):
    sys.exit("Set ANTHROPIC_API_KEY (see ../.env.example)")
client = anthropic.Anthropic()
