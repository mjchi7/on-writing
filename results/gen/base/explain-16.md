A **process** is an independent running program with its own memory space. A **thread** is a unit of execution *inside* a process. A process can have many threads, and they all share that process's memory.

## Process

- An instance of a running program (e.g., each browser window or each Python script you run).
- Has its **own isolated address space**: code, data, heap, and resources like open files.
- The OS keeps processes separated, so one process can't directly read or write another's memory.
- If one process crashes, others are generally unaffected.
- Communicating between processes requires **inter-process communication (IPC)**: pipes, sockets, shared memory, message queues, etc.
- Creating and switching between processes is relatively **expensive**.

## Thread

- A path of execution within a process. Every process has at least one (the main thread).
- Threads in the same process **share** the heap, global variables, and open files.
- Each thread has its **own** stack, registers, and program counter, so it can be at a different point in the code.
- Communication is easy and fast, because threads can just read and write shared data.
- Creating and switching between threads is **cheaper** than with processes.
- If one thread crashes (e.g., a segfault), it usually takes down the **whole process**.

## Side-by-side

| | Process | Thread |
|---|---|---|
| Memory | Separate address space | Shares process memory |
| Isolation | Strong | Weak |
| Creation / switching cost | Higher | Lower |
| Communication | IPC (slower, more setup) | Shared variables (fast) |
| Failure impact | Usually contained | Can crash the whole process |
| Main risk | Overhead | Race conditions, deadlocks |

## An analogy

Think of a **process** as a house and **threads** as the people living in it. Each house has its own kitchen, furniture, and address. The people in one house share everything inside it, which makes cooperation easy, but they can also get in each other's way (two people grabbing the same pan). To interact with a different house, you have to go outside and knock (IPC).

## When to use which

- **Use multiple threads** when tasks need to share a lot of data and you want low overhead, e.g., a server handling many requests or a UI that stays responsive while work happens in the background. You'll need locks or other synchronization to avoid race conditions.
- **Use multiple processes** when you want isolation and fault tolerance, e.g., Chrome runs each tab in a separate process so one bad page doesn't crash the browser. Processes are also a common way to get true parallelism in languages with a global lock, like CPython's GIL (Python's `multiprocessing` module).
