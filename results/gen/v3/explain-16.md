A process is a running program with its own private memory. A thread is a single sequence of instructions that runs inside a process. One process can have many threads, and all threads in the same process share that process's memory.

## Processes

When you start a program, the operating system creates a process for it. The operating system gives each process its own:

- memory address space, so one process cannot read or write another process's memory
- open files and network connections
- security permissions, such as the user it runs as

Because the memory is separate, a crash in one process does not damage other processes. For example, Chrome runs most tabs in separate processes. If one tab crashes, the other tabs keep running.

Processes can still exchange data, but they must use a channel that the operating system provides. Examples are pipes, sockets, files, and shared memory regions that both processes set up on purpose.

## Threads

Every process starts with one thread. The program can then create more threads. Each thread has its own stack and its own CPU register values, so it can be at a different point in the code. All threads in a process share the heap, the global variables, and the open files.

Because threads share memory, they can exchange data by reading and writing the same variables. This is fast. It also causes bugs. If two threads change the same variable at the same time without a lock, the result can be wrong. This kind of bug is called a **race condition**.

## Comparison

| | Process | Thread |
|---|---|---|
| Memory | Own address space | Shares the memory of its process |
| Cost to create | Higher, because the OS must set up a new address space | Lower |
| Communication | Through OS channels, such as pipes or sockets | Through shared variables, protected by locks |
| Effect of a crash | Other processes keep running | Usually ends the whole process, with all its threads |
| Switch between them | Slower, because the CPU must change the memory mapping | Faster |

## A short example

This Python program runs the same function once in a thread and once in a separate process. The function adds an item to a list.

```python
import threading
import multiprocessing

results = []

def work():
    results.append("done")

if __name__ == "__main__":
    t = threading.Thread(target=work)
    t.start()
    t.join()
    print(len(results))  # 1: the thread changed the shared list

    p = multiprocessing.Process(target=work)
    p.start()
    p.join()
    print(len(results))  # still 1: the child process changed its own copy
```

The thread wrote to the same list that the main program reads. The child process received a copy of the list, so its change stayed in the child's memory.

## When to use which

- Use threads when the tasks must share a lot of data and you trust all of the code. A web server that handles each request in a thread is a common example.
- Use processes when you need isolation. For example, use them to run untrusted code, or to make sure that a crash in one task does not stop the others.

## Caveats

- In standard CPython, a lock called the Global Interpreter Lock (GIL) lets only one thread run Python code at a time. So Python threads help with tasks that wait on the network or disk, but they do not speed up CPU-heavy work. For CPU-heavy work in Python, use processes. Python 3.13 added an optional build without the GIL.
- On Linux, the kernel creates both processes and threads with the same system call, `clone()`. The difference is in which resources the new task shares with its parent. So the line between the two is a set of choices about sharing, and some systems mix them.
