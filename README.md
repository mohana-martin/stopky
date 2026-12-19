# ⏱️ Stopky - A Python Stopwatch

![Python Versions](https://img.shields.io/pypi/pyversions/stopky)
[![Coverage badge](https://github.com/mohana-martin/stopky/raw/python-coverage-comment-action-data/badge.svg)](https://github.com/mohana-martin/stopky/tree/python-coverage-comment-action-data)

Stopky is a lightweight and flexible class for measuring elapsed time with ease. It provides a simple interface for creating stopwatches, supporting features like autostart, custom start values, and logging integration.

## ⚠️ Common Mistake

Have you measured elapsed time using Python's built-in `time.time` like this:

```python
import time

start = time.time()
# ... some code to measure ...
end = time.time()
elapsed = end - start
```

While this approach works most of the time, it is prone to errors especially due to relying on the system clock and its updates via NTP or other time synchronization mechanisms. These updates can cause jumps in the current time, leading to inaccurate or even negative elapsed times.

## ✅ Stopky Solution

Stopky addresses this issue by utilizing `time.perf_counter`, and builds it into a reliable stopwatch class.

### Simple example:
```python
from stopky import Stopky

timer = Stopky()
# ... some code to measure ...
timer.stop()
# ... some more code to measure ...
print(f"Elapsed time: {timer.total_seconds()}") 
```

There is no need to pass around start and end times and figure out if the implicit timer is still running or not.

### Advanced example:

```python
from stopky import Stopky

class Example:
    def __init__(self):
        self.timer = Stopky()

    def run(self):
        self.timer.reset()
        self.timer.start()
        # ... some code ...
        while self.timer.total_seconds() <= 5:
            # ... some code ...
            if success_condition:
                self.timer.stop()
                break
        else:
            # ... some code ...
            return
        # ... some code ...
        print(f"Elapsed time: {self.timer.total_seconds()}")
```

## 📦 Installation

You can install Stopky using pip:
```bash
pip install stopky
```

