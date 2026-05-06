from argparse import Namespace
import pytest

from gemini_data_extractor import cli


def test_get_api_key_from_env(monkeypatch):
    args = Namespace(api_key=None)
    monkeypatch.setenv("GEMINI_API_KEY", "envkey")
    assert cli._get_api_key(args) == "envkey"


def test_get_api_key_from_arg():
    args = Namespace(api_key="argkey")
    assert cli._get_api_key(args) == "argkey"


def test_get_api_key_raises(monkeypatch):
    args = Namespace(api_key=None)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(ValueError):
        cli._get_api_key(args)


def test_get_file_path(tmp_path):
    f = tmp_path / "in.txt"
    f.write_text("x")
    args = Namespace(path=str(f))
    assert cli._get_file_path(args) == str(f)


def test_get_file_path_missing():
    args = Namespace(path=None)
    with pytest.raises(ValueError):
        cli._get_file_path(args)


def test_get_prompt_path_slides(monkeypatch):
    args = Namespace(slides_prompt=True, prompt_path=None)
    # SLIDES_PROMPT_PATH exists in package; we just ensure function returns path or raises if missing
    p = cli._get_prompt_path(args)
    assert p is not None
