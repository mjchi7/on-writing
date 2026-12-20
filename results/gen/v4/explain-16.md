A process is a running program with its own separate memory. A thread is a sequence of instructions that runs inside a process. One process can have many threads, and all threads in the same process share that process's memory.

## Process

When you start a program, the operating system creates a process for it. The operating system gives each process its own memory space, its own list of open files, and its own security settings. One process cannot read or change the memory of another process unless both of them set up a special channel for it. Examples of such channels are pipes, sockets, and shared memory files.

Because of this separation, a crash in one process usually does not affect other processes. Web browsers such as Chrome use this. They run each tab, or each group of tabs, in its own process. If one web page crashes its process, the other tabs keep working.

## Thread

Every process starts with one thread. The program can then create more threads. Each thread runs its own code at the same time as the other threads. On a computer with several CPU cores, the threads can run on different cores at the same moment.

Each thread has two private things:

- Its own stack. The stack is the memory that holds the thread's local variables and the list of function calls that are in progress.
- Its own registers. Registers hold the values that the CPU is working on right now, including the position of the next instruction.

Everything else is shared with the other threads in the process. This includes global variables, the heap, and open files. The heap is the memory that holds the objects that the program creates while it runs.

For example, a web server can use one thread for each incoming request. All threads read from the same cache in memory. So a value that one request puts in the cache is available to all later requests at once, with no copying.

## Comparison

| | Process | Thread |
|---|---|---|
| Memory | Its own, separate from other processes | Shared with the other threads in the same process |
| Cost to create | Higher, because the operating system sets up a new memory space | Lower, because it uses the existing memory space |
| Data exchange | Through pipes, sockets, or files, which is slower | Through shared variables, which is fast |
| Effect of a crash | Usually only that process stops | A crash in one thread usually stops the whole process |
| Main risk | Overhead of creating processes and passing data | Two threads change the same data at the same time |

## The main risk with threads

Shared memory is fast, but it can produce wrong results when two threads change the same data. This error is called a race condition.

Say that a counter has the value 100, and two threads each want to add 1. Each thread does three steps: it reads the value, adds 1, and writes the result back. If both threads read 100 before either one writes, both write 101. The correct value is 102, so one addition is lost.

Programs prevent this with a lock, which lets only one thread at a time run a given piece of code. Here is the problem and the fix in Python:

```python
import threading

counter = 0
lock = threading.Lock()

def add_many():
    global counter
    for _ in range(100_000):
        with lock:  # only one thread at a time runs the next line
            counter += 1

threads = [threading.Thread(target=add_many) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(counter)  # 400000 with the lock; without it, the result can be lower
```

Separate processes do not have this problem with normal variables, because each process has its own copy.

## How to choose

- Use threads when the tasks must share a lot of data, or when you need many small tasks that start quickly.
- Use processes when the tasks must be isolated from each other, so that one failure or one security problem does not affect the others.
- Some languages limit threads. In standard Python (CPython), a lock called the Global Interpreter Lock lets only one thread run Python code at a time. So Python programs often use processes to use several CPU cores for heavy calculations.
