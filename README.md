# Basic Algorithms and Data Structures Project

## Basic Algorithms and Data Structures

> **Course**: Go IT — Tier 1 Common  
> **Block**: Basic Algorithms and Data Structures  
> **Tasks**: 3 main tasks

---

## 📋 Contents

1. [Task 1: Recursive File Copying](#task-1)
2. [Task 2: Koch Snowflake Fractal](#task-2)
3. [Task 3: Sorting Algorithm Comparison](#task-3)
4. [Project Structure](#project-structure)
5. [Dependency Installation](#dependency-installation)
6. [Running the Programs](#running-the-programs)

---

## Task 1

### Recursive File Copying and Sorting by Extension

**File**: `task_1.py`  
**README**: `TASK_1_README.md`

#### Description

The program recursively traverses all files in the source directory, including subdirectories, copies them to the destination directory, and organizes them into subdirectories named after file extensions.

#### Key Features

- ✅ Command-line argument parsing, with `dist` as the default destination
- ✅ Recursive directory traversal
- ✅ Automatic sorting by file extension
- ✅ Exception handling and access error processing
- ✅ Cross-platform path handling

#### Usage

```bash
python task_1.py <source_directory> [destination_directory]

# Examples:
python task_1.py ./my_files                  # Copies files to ./dist
python task_1.py ./my_files ./organized      # Copies files to ./organized
