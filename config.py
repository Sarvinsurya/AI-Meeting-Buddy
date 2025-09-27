import os
from dotenv import load_dotenv

load_dotenv()

# AI API Configuration (supports OpenAI, DeepSeek, OpenRouter, etc.)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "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")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")  # For DeepSeek via OpenRouter
AI_MODEL = os.getenv("AI_MODEL", "deepseek/deepseek-chat")  # DeepSeek model via OpenRouter

# Alternative configurations:
# For direct OpenAI: 
#   OPENAI_BASE_URL = "https://api.openai.com/v1"
#   AI_MODEL = "gpt-3.5-turbo"
# For DeepSeek direct:
#   OPENAI_BASE_URL = "https://api.deepseek.com/v1" 
#   AI_MODEL = "deepseek-chat"

# Application Configuration
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
APP_PORT = int(os.getenv("APP_PORT", "8000"))
DEBUG = os.getenv("DEBUG", "True").lower() == "true"

# Supabase Configuration
SUPABASE_URL = os.getenv("SUPABASE_URL", "https://pbigwnpzvduzjodjfntm.supabase.co")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBiaWd3bnB6dmR1empvZGpmbnRtIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTg5MDU0NzUsImV4cCI6MjA3NDQ4MTQ3NX0.1xi5vjO-2eACQ78jeRDNyBN2Z8NgCYcYD-vlO7_lVQ8")

# Database Mode
USE_SUPABASE = os.getenv("USE_SUPABASE", "True").lower() == "true"

# Meeting Configuration
DEFAULT_MEETING_DURATION = int(os.getenv("DEFAULT_MEETING_DURATION", "60"))  # minutes
BUFFER_TIME = int(os.getenv("BUFFER_TIME", "30"))  # minutes before next available slot
TIMEZONE_CHENNAI = os.getenv("TIMEZONE_CHENNAI", "Asia/Kolkata")
TIMEZONE_GERMANY = os.getenv("TIMEZONE_GERMANY", "Europe/Berlin")
