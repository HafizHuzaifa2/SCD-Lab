# Lab 07 – Concurrent Programming and Multitasking

## Objective
To design and implement concurrent programming mechanisms.

## Overview
This lab studies multitasking through threads and processes. Thread-based multitasking runs multiple threads within one process and is useful for I/O-bound work. Process-based multitasking uses separate processes and is suitable for CPU-bound work.

## Key Concepts
- Multitasking and multithreading
- Creating threads using a target function or by extending `threading.Thread`
- Naming threads and using `join()`
- Pausing tasks with `time.sleep()`
- Global Interpreter Lock (GIL)
- Process creation using `multiprocessing`
- Comparing threads and processes

## Tasks
The manual includes exercises for running two threads, naming threads, controlling thread timing with `sleep()`, creating processes, and comparing threads with processes.

## Files
- `Lab7.docx` – Lab manual.
- `task1.py` to `task5.py` and `task3b` – Task implementations.
