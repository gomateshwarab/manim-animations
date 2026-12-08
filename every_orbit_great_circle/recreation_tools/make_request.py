"""Write the production request page from the run's prompt.txt.

Usage: python3 make_request.py <prompt.txt> <run_id> <out.md>
"""

import sys
from pathlib import Path

prompt_path, run_id, out = sys.argv[1], sys.argv[2], sys.argv[3]
paragraphs = Path(prompt_path).read_text(encoding="utf-8").strip().split("\n\n")
quoted = "\n>\n".join("> " + p.strip() for p in paragraphs)
page = (
    "# Production request: Every Orbit Is a Great Circle\n\n"
    f"The prompt given to the Mythos six-agent chain (run `{run_id}`). "
    "The operating Claude session wrote this prompt and then answered every stage of the chain.\n\n"
    f"{quoted}\n"
)
Path(out).write_text(page, encoding="utf-8")
