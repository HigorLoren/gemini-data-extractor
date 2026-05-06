# gemini-data-extractor

A CLI tool that extracts structured data from PDFs and images using Google's Gemini AI models, saving the result as Markdown.

## Requirements

- Taskfile ([installation](https://taskfile.dev/#/installation))
- UV - Python package and project manager ([installation](https://docs.astral.sh/uv/getting-started/installation/))
- A Gemini API key ([get one here](https://aistudio.google.com/apikey))

## Installation

```sh
task install
```

This will install the `gde` CLI tool and create a `.env` file from `.env.example`. Set your API key there:

```sh
GEMINI_API_KEY=your_api_key_here
```

### Environment variables

| Variable            | Required | Default                 | Description                                                            |
| ------------------- | -------- | ----------------------- | ---------------------------------------------------------------------- |
| `GEMINI_API_KEY`    | Yes      | —                       | Gemini API key                                                         |
| `MODEL_ID`          | No       | `gemini-2.5-flash-lite` | Gemini model to use                                                    |
| `SUFFIX_FOR_OUTPUT` | No       | `.content-extracted.md` | Suffix appended to the input filename when no output path is specified |

## Usage

```sh
gde --path <file> [options]
```

Run `gde --help` for all available options or check the [CLI reference](src/gemini_data_extractor/README.md).

## Contributing

```sh
# Set up the development environment
task dev

# Run tests
task test

# Lint and format
task lint
task format-code
```

Run `task` to see all available tasks.
