# ⏱️ Stopky - A Python Stopwatch

![Python Versions](https://img.shields.io/pypi/pyversions/stopky)
[![Coverage badge](https://github.com/mohana-martin/stopky/raw/python-coverage-comment-action-data/badge.svg)](https://github.com/mohana-martin/stopky/tree/python-coverage-comment-action-data)

Stopky is a lightweight and flexible class for measuring elapsed time with ease. It provides a simple interface for creating stopwatches, supporting features like autostart, custom start values, and logging integration.

## ⚠️ Common Mistake with `time.time`

Have you measured elapsed time using Python's built-in `time.time` like this:

```python
import time

start = time.time()
# ... some code ...
end = time.time()
elapsed = end - start
```

While this approach works most of the time, it is prone to errors especially due to relying on the system clock and its updates via NTP or other time synchronization mechanisms. These updates can cause jumps in the current time, leading to inaccurate or even negative elapsed times.

## ✅ Stopky's Solution

Stopky addresses this issue by utilizing `time.perf_counter`, and builds it into a consistent, fully tested stopwatch class called `Stopky`.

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
        self.timer = Stopky(name="Example")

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

`Stopky` class utilizes Python's standard library [logging](https://docs.python.org/3/library/logging.html) module to automatically log the actions (i.e. `start`, `stop`, and `reset`). It logs these actions into a dedicated logger under the default name "stopky" or, if provided a logger during initialization, it by default creates a child logger under the provided logger.

Logging levels and format can be configured using the standard logging configuration methods provided by Python's [logging](https://docs.python.org/3/library/logging.html) module.

## 📦 Installation

You can install Stopky using pip:
```bash
pip install stopky
```

