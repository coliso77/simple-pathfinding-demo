# Pathfinding Visualizer

An interactive 2D grid pathfinding visualizer built with Python and Pygame. Watch Breadth-First Search, Depth-First Search, and A* navigate around custom obstacles in real time.

<p align="center">
  <img src="assets/demo.gif" alt="Demo of the app" width="400" />
</p>

## Features

**Multiple Algorithms**: Switch between BFS, DFS, and A* via the in-app dropdown menu, complete with built-in algorithm descriptions.
**Interactive Grid Editing**: Draw and erase custom obstacle walls on the fly.
**Dynamic Goal Placement**: Relocate the target node anywhere on the grid to instantly recalculate paths.

## Controls

**Left Click**: Add or remove obstacle blocks.
**Right Click**: Move the goal position to the selected tile.
**UI Dropdown**: Select the active pathfinding algorithm and view algorithm details.

## Tech Stack

**Language**: Python
**Libraries**: pygame, pygame_gui

## Getting Started

1. Clone the repository:
```bash
git clone https://https://github.com/coliso77/simple-pathfinding-demo
cd simple-pathfinding-demo
```
2. Install dependencies:
```bash
pip install pygame pygame_gui
```
3. Run the visualizer:
```bash
python main.py
```