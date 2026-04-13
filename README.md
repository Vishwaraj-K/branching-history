# Branching History Engine (CLI Prototype)

## What this is

A simple Python-based system that allows you to explore **branching histories** instead of a single linear flow.

Each input creates a node. From any point, you can:

* continue forward
* go back
* create alternate paths
* revisit previous branches

Instead of overwriting history, all possible paths are preserved.

---

## Why this exists

Most systems (like chats, calculators, or undo history) are **linear**.

This prototype explores a different idea:

> What if history could branch, and you could navigate between different possible futures?

---

## Features

* Add new nodes (continue a path)
* Go back to previous node
* Move forward to existing branches
* View current node, parent, and available choices
* View full path from root to current

---

## Example Run

```text
Enter starting point: hi
0 hi

Current node: 0 hi
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? how r u?
Moved to: 1 how r u?

Current node: 1 how r u?
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? i'm fine
Moved to: 2 i'm fine

Current node: 2 i'm fine
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: b
Moved back to: 1 how r u?

Current node: 1 how r u?
Choices from here:
  0: i'm fine
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? i'm sad
Moved to: 3 i'm sad

Current node: 3 i'm sad
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? why? wt happened?
Moved to: 4 why? wt happened?

Current node: 4 why? wt happened?
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: b
Moved back to: 3 i'm sad

Current node: 3 i'm sad
Choices from here:
  0: why? wt happened?
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: f
  0: why? wt happened?
Enter choice number: 0
Moved to: 4 why? wt happened?

Current node: 4 why? wt happened?
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: p
Story so far: hi → how r u? → i'm sad → why? wt happened?

Current node: 4 why? wt happened?
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: b
Moved back to: 3 i'm sad

Current node: 3 i'm sad
Choices from here:
  0: why? wt happened?
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: b
Moved back to: 1 how r u?

Current node: 1 how r u?
Choices from here:
  0: i'm fine
  1: i'm sad
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: f
  0: i'm fine
  1: i'm sad
Enter choice number: 0
Moved to: 2 i'm fine

Current node: 2 i'm fine
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? how abt we meet for coffee tmrw?
Moved to: 5 how abt we meet for coffee tmrw?

Current node: 5 how abt we meet for coffee tmrw?
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: p
Story so far: hi → how r u? → i'm fine → how abt we meet for coffee tmrw?

Current node: 5 how abt we meet for coffee tmrw?
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? sure
Moved to: 6 sure

Current node: 6 sure
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: b
Moved back to: 5 how abt we meet for coffee tmrw?

Current node: 5 how abt we meet for coffee tmrw?
Choices from here:
  0: sure
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? i'm busy
Moved to: 7 i'm busy

Current node: 7 i'm busy
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? sometime later then
Moved to: 8 sometime later then

Current node: 8 sometime later then
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: a
What happens next? sure
Moved to: 9 sure

Current node: 9 sure
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: p
Story so far: hi → how r u? → i'm fine → how abt we meet for coffee tmrw? → i'm busy → sometime later then → sure

Current node: 9 sure
No choices yet.
Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: q
```

---

## How to run

```bash
python main.py
```

---

## Current Scope

* In-memory tree structure
* CLI-based interaction
* No persistence yet
* No UI

---

## Future Ideas

* Calculator mode (branching computation history)
* Persistent storage (file / database)
* Better navigation and search
* Visual interface

---

## Core Idea

A **branching state system** where multiple futures can coexist, instead of being overwritten.

---
