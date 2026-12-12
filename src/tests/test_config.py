"""Config tests"""
def test_settings_load():
    from src.shared.config import Settings
    import os
    os.environ["DATABASE_URL"] = "postgresql://test:test@localhost/test"
    os.environ["SECRET_KEY"] = "test-secret-key-for-testing-only"
    settings = Settings()
    assert settings.DATABASE_URL == "postgresql://test:test@localhost/test"
    assert settings.SECRET_KEY == "test-secret-key-for-testing-only"
