import importlib.resources as resources

from gemini_data_extractor.constants import DEFAULT_PROMPT_FILE, SLIDES_PROMPT_FILE


def _get_prompt_path(name: str) -> str:
    path = resources.files("gemini_data_extractor.prompts").joinpath(name)
    with resources.as_file(path) as path:
        return path.as_posix()


def get_slides_prompt_path() -> str:
    return _get_prompt_path(SLIDES_PROMPT_FILE)


def get_default_prompt_path() -> str:
    return _get_prompt_path(DEFAULT_PROMPT_FILE)
