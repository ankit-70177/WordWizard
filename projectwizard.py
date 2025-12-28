# wizard

A tiny, beginner-friendly Python project for Hacktoberfest — generates wizard names and spells from a combinable set of words. Perfect for learning packaging, tests, and contributing.

## Features
- CLI to generate wizard names and spells.
- Small, well-tested codebase.
- Good first issues and contribution guidelines.

## Quick start

Clone the repo and run:

```bash
python -m venv .venv
source .venv/bin/activate   # on Windows use `.venv\Scripts\activate`
pip install -r requirements.txt
python -m wizard.cli --name   # generate a wizard name
python -m wizard.cli --spell  # generate a spell
