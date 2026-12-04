<<<<<<< HEAD
# Music Playlist Engine

**Course:** Data Structures and Algorithms  
**Language:** Python 3  
**Project:** Music Playlist Engine

## 1. Project description

This project implements a playlist management engine using three linked-list structures:

1. Singly linked list
2. Doubly linked list
3. Circular singly linked list

Each node stores a `Song` object. The program manages song information and simulates playlist navigation. It does not play audio and does not include a graphical user interface, database, or external API.

## 2. Files

- `music_playlist.py` — main implementation, demonstration, and a built-in test routine.
- `test_playlist.py` — separate tests for the required operations and edge cases.
- `README.md` — setup and running instructions.
- `report.md` — project report, structure diagrams, complexity analysis, and conclusion.

## 3. Requirements

- Python 3.8 or later
- No third-party packages are required.

## 4. How to run

Open the project folder in VS Code.

Run the main program:

```bash
python music_playlist.py
```

The program runs its built-in assertions and then displays demonstrations of the three playlist types.

Run the separate test file:

```bash
python test_playlist.py
```

Expected final test message:

```text
All playlist tests passed.
```

## 5. Song information

Every `Song` object stores:

- `song_id` — integer or string; unique within one playlist.
- `title` — song title.
- `artist` — artist name.
- `album` — album name.
- `duration` — positive integer representing seconds.

Two songs may have the same title, but they cannot have the same ID in the same playlist.

## 6. Implemented operations

| Method | Purpose |
|---|---|
| `add_song(song)` | Adds a song at the end |
| `insert_song(position, song)` | Inserts at a zero-based position |
| `remove_song(song_id)` | Removes a song by ID |
| `search_song(title)` | Returns all exact title matches, ignoring case |
| `current_song()` | Returns the selected song |
| `next_song()` | Moves to the next song |
| `previous_song()` | Moves backward in the doubly linked playlist |
| `display_playlist()` | Displays songs in playlist order |
| `total_duration()` | Calculates total duration in seconds |
| `reverse_playlist()` | Reverses node links without swapping song records |

## 7. Important behavior

- The first inserted song becomes the current song.
- Later insertions do not change the current song.
- Reversing the playlist preserves the current node.
- In a linear playlist, next at the last song leaves the current song unchanged.
- In a doubly linked playlist, previous at the first song leaves the current song unchanged.
- In a circular playlist, next from the tail moves to the head.
- If the current song is removed, its successor is selected when available; otherwise its predecessor is selected. In a circular playlist, the circular successor is selected.
- An empty playlist has `head`, `tail`, and `current` set to `None`.
- Circular traversal is limited to the number of nodes or stops when it returns to the starting node.

## 8. Demo data

| Song | ID | Duration |
|---|---:|---:|
| Song A | 1 | 180 seconds |
| Song B | 2 | 240 seconds |
| Song C | 3 | 200 seconds |
| **Total** | | **620 seconds** |

## 9. Design note

The implementation uses node references (`head`, `tail`, `current`, `cur`, `prev`, and `nxt`) to connect and navigate nodes. The playlist itself is not stored in a Python list, dictionary, set, or deque. The search method returns a Python list because the assignment permits a collection for search results.
## 1o. Student information

**Name** : Bethlehem shegaw
**ID** : UGR/3310/17
=======
# Data Structures and Algorithms (DSA)

A collection of academic assignments, practical exercises, and projects developed using Python as part of the Data Structures and Algorithms course.

## Student Information

- **Name:** Bethlehem Shegaw Kassie
- **University:** Addis Ababa University
- **Department:** Software Engineering
- **Programming Language:** Python

## About This Repository

This repository contains practical implementations of various data structures and algorithms. It focuses on applying theoretical concepts through programming, developing problem-solving skills, and understanding the functionality and efficiency of different algorithms.

## Topics Covered

- Arrays and Linked Lists
- Stacks and Queues
- Trees and Graphs
- Searching and Sorting Algorithms
- Recursion
- Algorithm Analysis and Complexity

## Technologies and Tools

- Python
- Visual Studio Code
- Git and GitHub

## Repository Organization

Each project is organized in a separate directory containing its source code, documentation, and other relevant files.

## Learning Objectives

- Implement fundamental data structures and algorithms.
- Develop logical thinking and problem-solving skills.
- Understand algorithm functionality and efficiency.
- Apply theoretical knowledge to practical programming problems.
- Improve programming and code organization skills.

## Author

**Bethlehem Shegaw Kassie**

Software Engineering Student  
Addis Ababa University

---

*Maintained for academic coursework, practical implementation, and continuous learning.*
>>>>>>> 8a2d049c6e8dd8e3fe87dbda1cc3682168977f26
