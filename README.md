# Depth-Limited Search (DLS) Visualizer

<p align="center">
  <strong>Interactive PySide6 desktop visualizer for Depth-Limited Search on directed graphs</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/GUI-PySide6%20(Qt6)-41CD52?style=flat-square&logo=qt&logoColor=white" alt="PySide6">
  <img src="https://img.shields.io/badge/Topic-Artificial%20Intelligence-orange?style=flat-square" alt="AI">
</p>

A university Artificial Intelligence project that implements **Depth-Limited Search (DLS)** and visualizes the traversal step by step inside a themeable dark-mode **PySide6** interface.

## Screenshots

| Graph & Limit Input | Search Output & Execution Trace |
| :---: | :---: |
| ![DLS Input](docs/screenshots/dls-input.png) | ![DLS Output](docs/screenshots/dls-output.png) |

## Features

- **Custom Accent Theming:** Choose your UI accent color on launch.
- **Dynamic Graph Builder:** Add or remove nodes and define comma-separated adjacency lists directly in the GUI.
- **Configurable Search Parameters:** Set `Start Node`, `Goal Node`, and `Depth Limit`.
- **Step-by-Step Execution Trace:** Inspect every `visiting`, `expanded`, `cutoff`, and `goal_found` action alongside total nodes visited and search path.
- **Standalone Algorithm Module:** Run `dls.py` independently from the terminal for quick graph testing.

## Project Structure

```text
AI/
├── dls.py              # Core DLS implementation (stack-based with execution trace)
├── GUI.py              # PySide6 desktop interface (Color chooser, Input & Output pages)
└── docs/
    └── screenshots/    # Captured GUI previews
```

## Getting Started

```bash
pip install PySide6
python GUI.py
```

To run the standalone CLI example in `dls.py`:

```bash
python dls.py
```

## Algorithm Overview

`dls(graph, start, goal, depth_limit)` performs an iterative stack-based DFS bounded by `depth_limit`, returning:

- `goal_found` — whether the target node was reached
- `cutoff_occurred` — whether exploration stopped due to reaching the depth limit
- `path` — traversal order of visited nodes
- `execution_steps` — detailed per-step log (`node`, `depth`, `action`)
- `visited_nodes` — set of explored nodes
