from argparse import Namespace
import pytest

from gemini_data_extractor import cli


# --- argparse configuration ---


def test_path_is_required(tmp_path):
    parser = cli._setup_argparser()
    with pytest.raises(SystemExit):
        parser.parse_args(["--api-key", "k"])


def test_prompt_group_rejects_path_and_inline(tmp_path):
    f = tmp_path / "f.txt"
    f.write_text("x")
    parser = cli._setup_argparser()
    with pytest.raises(SystemExit):
        parser.parse_args(["--path", str(f), "--prompt-path", str(f), "--prompt", "x"])


def test_prompt_group_rejects_path_and_slides(tmp_path):
    f = tmp_path / "f.txt"
    f.write_text("x")
    parser = cli._setup_argparser()
    with pytest.raises(SystemExit):
        parser.parse_args(
            ["--path", str(f), "--prompt-path", str(f), "--slides-prompt"]
        )


def test_output_group_rejects_path_and_stdout(tmp_path):
    f = tmp_path / "f.txt"
    f.write_text("x")
    parser = cli._setup_argparser()
    with pytest.raises(SystemExit):
        parser.parse_args(["--path", str(f), "--output", "out.md", "--output-stdout"])


def test_parser_accepts_valid_args(tmp_path):
    f = tmp_path / "f.txt"
    f.write_text("x")
    parser = cli._setup_argparser()
    args = parser.parse_args(
        ["--path", str(f), "--api-key", "k", "--slides-prompt", "--output-stdout"]
    )
    assert args.path == str(f)
    assert args.api_key == "k"
    assert args.slides_prompt is True
    assert args.output_stdout is True


# --- business logic ---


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


def test_get_prompt_path_slides():
    args = Namespace(slides_prompt=True, prompt_path=None)
    p = cli._get_prompt_path(args)
    assert p is not None
