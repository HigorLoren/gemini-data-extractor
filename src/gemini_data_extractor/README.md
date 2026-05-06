# CLI Reference

```
gde --path PATH [options]
```

## Required

| Argument      | Description                                          |
| ------------- | ---------------------------------------------------- |
| `--path PATH` | Path to the file to extract data from (PDF or image) |

## Authentication

API key is required. Provide via argument or `GEMINI_API_KEY` environment variable (_.env file_).

| Argument            | Description                                                         |
| ------------------- | ------------------------------------------------------------------- |
| `--api-key API_KEY` | Gemini API key (overrides `GEMINI_API_KEY` env var if both are set) |

## Prompt (optional)

**Choose one.** Uses the built-in default prompt if no prompt argument is provided.

| Argument             | Description                                                |
| -------------------- | ---------------------------------------------------------- |
| `--prompt-path PATH` | Path to a custom prompt file (extension will not be added) |
| `--prompt PROMPT`    | Inline prompt text                                         |
| `--slides-prompt`    | Use the built-in slides prompt                             |

## Output (optional)

**Choose one.** Saves next to the input file if no output argument is provided.

| Argument          | Description                                                       |
| ----------------- | ----------------------------------------------------------------- |
| `--output PATH`   | Path to save the extracted Markdown (extension will not be added) |
| `--output-stdout` | Print extracted Markdown to stdout                                |

## Other

| Argument    | Description                |
| ----------- | -------------------------- |
| `--verbose` | Enable verbose output      |
| `--help`    | Show help message and exit |

## Examples

```sh
# Extract using default prompt, save next to input file
gde --path ~/Desktop/document.pdf

# Extract using inline prompt, print to stdout
gde --path ~/Desktop/document.pdf --prompt "List all dates mentioned" --output-stdout

# Extract using custom prompt file, save to specific path
gde --path ~/Desktop/document.pdf --prompt-path ~/prompts/my-prompt.md --output ~/Desktop/output.md

# Extract slides
gde --path ~/Desktop/slides.pdf --slides-prompt
```
