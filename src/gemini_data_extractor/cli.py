from argparse import ArgumentParser, Namespace
from rich_argparse import RichHelpFormatter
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
        formatter_class=RichHelpFormatter,
    )

    argparser.add_argument(
        "--path",
        help="Path to file to extract data from. Example: ~/Desktop/mydocument.pdf",
        required=True,
        type=str,
    )

    auth_group = argparser.add_argument_group(
        "authentication", "Required: provide via argument or GEMINI_API_KEY env var"
    )
    auth_group.add_argument(
        "--api-key",
        help="Gemini API key (overrides GEMINI_API_KEY env var if both are set)",
        type=str,
    )

    prompt_group = argparser.add_argument_group(
        "prompt", "Prompt source (choose one; uses built-in default if omitted)"
    )
    prompt_exclusive = prompt_group.add_mutually_exclusive_group()

    prompt_exclusive.add_argument(
        "--prompt-path",
        help="Path to a custom prompt file (extension will NOT be added). Example: ~/Desktop/prompt.md",
        type=str,
        metavar="PATH",
    )
    prompt_exclusive.add_argument("--prompt", help="Inline prompt text", type=str)
    prompt_exclusive.add_argument(
        "--slides-prompt", help="Use the built-in slides prompt", action="store_true"
    )

    output_group = argparser.add_argument_group(
        "output", "Output destination (choose one; saves next to input file if omitted)"
    )
    output_exclusive = output_group.add_mutually_exclusive_group()

    output_exclusive.add_argument(
        "--output",
        help="Path to save the extracted Markdown (extension will NOT be added). Example: ~/Desktop/output.md",
        type=str,
    )
    output_exclusive.add_argument(
        "--output-stdout",
        help="Print extracted Markdown to stdout",
        action="store_true",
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
        output_path=args.output,
        output_stdout=args.output_stdout,
        verbose=verbose,
    )


if __name__ == "__main__":
    main()
