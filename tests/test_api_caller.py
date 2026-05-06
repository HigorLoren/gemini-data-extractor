from types import SimpleNamespace
from gemini_data_extractor.api_caller import ApiCaller


def test_extract_with_prompt(monkeypatch, tmp_path):
    mock_client = SimpleNamespace()

    def generate_content(model, contents):
        return SimpleNamespace(text="mocked response")

    mock_client.models = SimpleNamespace(generate_content=generate_content)
    monkeypatch.setattr("google.genai.Client", lambda api_key=None: mock_client)

    file_path = tmp_path / "file.bin"
    file_path.write_bytes(b"binary content")

    caller = ApiCaller(api_key="test")
    result = caller.extract(path=str(file_path), prompt="my prompt")
    assert result == "mocked response"


def test_extract_with_prompt_path(monkeypatch, tmp_path):
    mock_client = SimpleNamespace()

    def generate_content(model, contents):
        return SimpleNamespace(text="from prompt path")

    mock_client.models = SimpleNamespace(generate_content=generate_content)
    monkeypatch.setattr("google.genai.Client", lambda api_key=None: mock_client)

    file_path = tmp_path / "file.bin"
    file_path.write_bytes(b"binary content")

    prompt_file = tmp_path / "prompt.txt"
    prompt_file.write_text("some prompt text", encoding="utf-8")

    caller = ApiCaller(api_key="test")
    result = caller.extract(path=str(file_path), prompt_path=str(prompt_file))
    assert result == "from prompt path"


def test_extract_both_prompt_and_prompt_path_raises(monkeypatch, tmp_path):
    mock_client = SimpleNamespace()
    mock_client.models = SimpleNamespace(
        generate_content=lambda m, c: SimpleNamespace(text="x")
    )
    monkeypatch.setattr("google.genai.Client", lambda api_key=None: mock_client)

    file_path = tmp_path / "file.bin"
    file_path.write_bytes(b"binary content")

    prompt_file = tmp_path / "prompt.txt"
    prompt_file.write_text("p", encoding="utf-8")

    caller = ApiCaller(api_key="test")
    try:
        caller.extract(path=str(file_path), prompt_path=str(prompt_file), prompt="p")
    except ValueError:
        return
    raise AssertionError(
        "Expected ValueError when both prompt and prompt_path provided"
    )


def test_extract_response_text_none_raises(monkeypatch, tmp_path):
    mock_client = SimpleNamespace()

    def generate_content_none(model, contents):
        return SimpleNamespace(text=None)

    mock_client.models = SimpleNamespace(generate_content=generate_content_none)
    monkeypatch.setattr("google.genai.Client", lambda api_key=None: mock_client)

    file_path = tmp_path / "file.bin"
    file_path.write_bytes(b"binary content")

    caller = ApiCaller(api_key="test")
    try:
        caller.extract(path=str(file_path), prompt="p")
    except ValueError:
        return
    raise AssertionError("Expected ValueError when response.text is None")
