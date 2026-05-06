from os import getenv

MODEL_ID = getenv("MODEL_ID", "gemini-2.5-flash-lite")

DEFAULT_PROMPT_FILE = "prompt-default.md"

SLIDES_PROMPT_FILE = "slides-prompt.md"

SUFFIX_FOR_OUTPUT = getenv("SUFFIX_FOR_OUTPUT", ".content-extracted.md")
