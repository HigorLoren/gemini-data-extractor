from pathlib import Path
from typing import Optional

from .api_caller import ApiCaller
from .constants import SUFFIX_FOR_OUTPUT


def run(
    api_key: str,
    file_path: str,
    prompt_path: Optional[str],
    prompt: Optional[str],
    output_path: Optional[str],
    output_stdout: Optional[bool],
    verbose: bool = False,
) -> None:
    if prompt_path and prompt:
        raise ValueError("Cannot provide both prompt_path and prompt")
    elif prompt_path is None and prompt is None:
        raise ValueError("Either prompt_path or prompt must be provided")

    if output_path and output_stdout:
        raise ValueError("Cannot provide both output_path and output_stdout")

    caller = ApiCaller(api_key)

    data = caller.extract(
        path=file_path, prompt_path=prompt_path, prompt=prompt, verbose=verbose
    )

    if output_stdout:
        print(data)
        return

    output_path_resolved: Path = (
        Path(output_path).resolve() if output_path else _build_output_path(file_path)
    )

    _save_markdown(output_path_resolved, data)

    print(f"Markdown saved in: {output_path_resolved}")


def _build_output_path(input_path: str) -> Path:
    return Path(input_path).with_suffix(SUFFIX_FOR_OUTPUT)


def _save_markdown(output_path: Path, content: str) -> None:
    output_path.write_text(content.strip("\n").strip() + "\n", encoding="utf-8")
