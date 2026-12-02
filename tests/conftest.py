# tests/conftest.py
import os

# ==============================================================================
# 1. Устанавливаем переменные окружения ДО импорта чего-либо из app
# ==============================================================================

# Обязательные OpenAI переменные (фейковые значения для unit-тестов)
os.environ["OPENAI_API_KEY"] = "sk-test-fake-key-for-ci-pipeline"
os.environ["OPENAI_BASE_URL"] = "https://api.openai.com/v1"
os.environ["OPENAI_MODEL"] = "gpt-4o"
os.environ["OPENAI_EMBEDDINGS_URL"] = "https://api.openai.com/v1/embeddings"
os.environ["OPENAI_EMBEDDINGS_MODEL"] = "text-embedding-3-small"

# Явно задаем тестовые значения для БД и Qdrant
# (хотя в config есть дефолты, в CI лучше быть максимально явным)
os.environ["POSTGRES_HOST"] = "localhost"
os.environ["POSTGRES_PORT"] = "5432"
os.environ["POSTGRES_DB"] = "test_db"
os.environ["POSTGRES_USER"] = "test"
os.environ["POSTGRES_PASSWORD"] = "test"
os.environ["QDRANT_HOST"] = "localhost"
os.environ["QDRANT_PORT"] = "6333"

os.environ["APP_ENV"] = "test"
os.environ["DEBUG"] = "false"

# ==============================================================================
# 2. Сбрасываем кэш get_settings
# ==============================================================================
# Из-за @lru_cache() в config.py, если настройки были прочитаны где-то ранее,
# они могут закэшироваться. Этот вызов гарантирует, что Settings()
# прочитает наши новые os.environ, а не старые значения.
from app.core.config import get_settings

get_settings.cache_clear()
