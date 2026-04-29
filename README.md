# Xadrez (Chess) — Python

Simple chess project implemented in Python.

## Overview

This repository contains a small chess project named "Xadrez". It provides core chess pieces, board and square abstractions to build a playable chess game or to use the classes for exercises and learning.

## Repository structure

- `main.py` — entry point for running the project
- `teste.py` — quick test / script file
- `Pieces/` — (additional piece assets or modules)
- `scr/Board.py` — board implementation
- `scr/Pieces.py` — piece definitions and logic
- `scr/Square.py` — square representation

## Requirements

- Python 3.12+ recommended
- pygame

## Quick start

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Run the project:

```bash
python main.py
```

## Development

- Save the moves in a text file (e.g., `moves.txt`) with the format: `e2 e4` (from square to square).
- Add functionality to read moves from the file and execute them on the board.
- Add a simple command-line interface to input moves directly.
- Add an engine to play against the user or to validate moves.

## Contributing

Contributions are welcome. Open an issue or submit a pull request with a short description of the change.

## License

See the `LICENSE` file in this repository.
