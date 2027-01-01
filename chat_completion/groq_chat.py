import os
import sys
from pathlib import Path

from groq import Groq


def main() -> int:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        env_file = Path(__file__).with_name(".env")
        if env_file.is_file():
            for line in env_file.read_text(encoding="utf-8").splitlines():
                name, separator, value = line.partition("=")
                if separator and name.strip() == "GROQ_API_KEY":
                    api_key = value.strip().strip("\"'")
                    break

    if not api_key:
        print(
            "Error: set GROQ_API_KEY in .env or the environment.",
            file=sys.stderr,
        )
        return 1

    prompt = input("You: ").strip()
    if not prompt:
        print("Error: a message is required.", file=sys.stderr)
        return 1

    client = Groq(api_key=api_key)
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=1,
        max_completion_tokens=2048,
        top_p=1,
        reasoning_effort="medium",
        stream=True,
        stop=None,
    )

    for chunk in completion:
        if chunk.choices:
            content = chunk.choices[0].delta.content
            if content:
                print(content, end="", flush=True)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
