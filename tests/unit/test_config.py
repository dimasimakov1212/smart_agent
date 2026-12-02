# tests/unit/test_config.py
import pytest

from app.core.config import get_settings


@pytest.fixture(autouse=True)
def clear_settings_cache():
    """Сбрасываем кэш перед каждым тестом"""
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_settings_loads_from_env():
    """Проверяем, что настройки читаются из окружения"""
    settings = get_settings()

    # Значения из conftest.py
    assert settings.OPENAI_API_KEY == "sk-test-fake-key-for-ci-pipeline"
    assert settings.APP_ENV == "test"
    assert settings.DEBUG is False


def test_database_url_format():
    """Проверяем, что DATABASE_URL формируется правильно"""
    settings = get_settings()

    expected = "postgresql+asyncpg://test:test@localhost:5432/test_db"
    assert settings.DATABASE_URL == expected


def test_database_url_sync_format():
    """Проверяем sync URL для Alembic"""
    settings = get_settings()

    expected = "postgresql+psycopg://test:test@localhost:5432/test_db"
    assert settings.DATABASE_URL_SYNC == expected


def test_database_url_checkpoint_format():
    """Проверяем URL для LangGraph Checkpointer"""
    settings = get_settings()

    expected = "postgresql://test:test@localhost:5432/test_db"
    assert settings.DATABASE_URL_CHECKPOINT == expected


def test_is_production_flag():
    """Проверяем флаг is_production"""
    settings = get_settings()
    assert settings.is_production is False  # APP_ENV = "test"


def test_settings_with_custom_env(monkeypatch):
    """Проверяем, что настройки можно переопределить через окружение"""
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("DEBUG", "true")

    # Сбрасываем кэш, чтобы новые значения подхватились
    get_settings.cache_clear()
    settings = get_settings()

    assert settings.APP_ENV == "production"
    assert settings.DEBUG is True
    assert settings.is_production is True
