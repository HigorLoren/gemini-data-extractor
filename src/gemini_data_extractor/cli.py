from argparse import ArgumentParser, Namespace
import os
from typing import cast
import warnings

from .prompts.load_prompt import get_default_prompt_path, get_slides_prompt_path
from .main import run


def _get_api_key(args: Namespace) -> str:
    api_key = args.api_key or os.getenv("GEMINI_API_KEY", None)

    if api_key is None:
        raise ValueError("Either api_key must be provided")

    return api_key


def _get_file_path(args: Namespace) -> str:
    file_path = args.path

    if file_path is None:
        raise ValueError("Path to input file must be provided")

    if file_path and not os.path.isfile(file_path):
        raise ValueError(f"Provided path does not exist or is not a file: {file_path}")

    return cast(str, file_path)


def _get_prompt_path(args: Namespace) -> str:
    if args.slides_prompt:
        return get_slides_prompt_path()

    if args.prompt_path is None:
        return get_default_prompt_path()

    prompt_path = args.prompt_path

    if prompt_path and not os.path.isfile(prompt_path):
        raise ValueError(
            f"Provided path does not exist or is not a file: {prompt_path}"
        )

    return cast(str, prompt_path)


def _setup_argparser() -> ArgumentParser:
    argparser = ArgumentParser(
        prog="gemini-data-extractor",
        description="Extract data from files using Gemini AI models",
    )
    auth_group = argparser.add_mutually_exclusive_group(required=False)

    auth_group.add_argument(
        "--api-key",
        help="API key for Gemini AI (can be provided as " + "GEMINI_API_KEY env var)",
        required=False,
    )

    argparser.add_argument(
        "--path", help="Path to file to extract data from", required=True
    )

    prompt_group = argparser.add_mutually_exclusive_group(required=False)

    prompt_group.add_argument(
        "--prompt-path", help="Path to prompt file", required=False
    )

    prompt_group.add_argument(
        "--prompt",
        help="Custom prompt",
        required=False,
    )

    prompt_group.add_argument(
        "--slides-prompt",
        help="Use slides prompt",
        action="store_true",
        required=False,
    )

    output_group = argparser.add_mutually_exclusive_group(required=False)

    output_group.add_argument(
        "--output-path", help="Path to save the extracted data", required=False
    )

    output_group.add_argument(
        "--output-stdout",
        help="Save extracted data to stdout",
        action="store_true",
        required=False,
    )

    argparser.add_argument(
        "--verbose",
        help="Enable verbose output",
        action="store_true",
        required=False,
        default=False,
    )

    return argparser


def main():
    warnings.filterwarnings("ignore", category=UserWarning)

    args = _setup_argparser().parse_args()

    api_key = _get_api_key(args)
    file_path = _get_file_path(args)
    prompt_path = _get_prompt_path(args) if not args.prompt else None
    verbose = bool(args.verbose)

    run(
        api_key=api_key,
        file_path=file_path,
        prompt_path=prompt_path,
        prompt=args.prompt,
        output_path=args.output_path,
        output_stdout=args.output_stdout,
        verbose=verbose,
    )


if __name__ == "__main__":
    main()
