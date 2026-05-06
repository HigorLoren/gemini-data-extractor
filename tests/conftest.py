import pytest
from types import SimpleNamespace


@pytest.fixture
def mock_genai_client(monkeypatch):
    class DummyResponse:
        def __init__(self, text):
            self.text = text

    mock_client = SimpleNamespace()

    def generate_content(model, contents):
        return DummyResponse("mocked response")

    mock_models = SimpleNamespace(generate_content=generate_content)
    mock_client.models = mock_models

    monkeypatch.setattr("google.genai.Client", lambda api_key=None: mock_client)
    return mock_client
