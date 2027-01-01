from getpass import getpass
import os
import sys
from pathlib import Path

from openai import OpenAI, OpenAIError


def main() -> int:
    api_key = os.environ.get("OLLAMA_API_KEY")
    if not api_key:
        env_file = Path(__file__).with_name(".env")
        if env_file.is_file():
            for line in env_file.read_text(encoding="utf-8").splitlines():
                name, separator, value = line.partition("=")
                if separator and name.strip() == "OLLAMA_API_KEY":
                    api_key = value.strip().strip("\"'")
                    break

    if not api_key and sys.stdin.isatty():
        try:
            api_key = getpass("Enter your Ollama API key: ")
        except EOFError:
            api_key = ""

    if not api_key:
        print(
            "Error: an Ollama API key is required.",
            file=sys.stderr,
        )
        return 1

    client = OpenAI(
        base_url="https://ollama.com/v1",
        api_key=api_key,
    )

    try:
        completion = client.chat.completions.create(
            model="deepseek-v4.1-flash",
            messages=[{"role": "user", "content": "Hello!"}],
        )
        print(completion.choices[0].message.content)
    except OpenAIError as exc:
        print(f"Error: Ollama API request failed: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
