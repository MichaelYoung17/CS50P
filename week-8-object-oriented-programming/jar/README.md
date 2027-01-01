## [Cookie Jar](https://cs50.harvard.edu/python/psets/8/jar/#cookie-jar)

### jar.py

```python
class Jar:

    def __init__(self, capacity=12):
        """Initialize jar with capacity; raise ValueError if invalid."""
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer.")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        """Return string of cookies as 🍪 emojis."""
        return "🍪" * self._size

    def deposit(self, n):
        """Add n cookies to jar; ValueError if exceeds capacity or negative."""
        if not isinstance(n, int) or n < 0 or self._size + n > self._capacity:
            raise ValueError("Invalid deposit amount.")
        self._size += n

    def withdraw(self, n):
        """Minus n cookies from jar; ValueError if not enough or negative."""
        if not isinstance(n, int) or n < 0 or n > self._size:
            raise ValueError("Invalid withdraw amount.")
        self._size -= n

    @property
    def capacity(self):
        """Return maximum capacity of the jar."""
        return self._capacity

    @property
    def size(self):
        """Return current number of cookies in the jar."""
        return self._size
```

### test_jar.py

```python
import pytest
from jar import Jar


def test_init():
    """Test initialization with valid and invalid capacities."""
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0
    jar = Jar(0)
    assert jar.capacity == 0
    with pytest.raises(ValueError):
        Jar(-1)
    with pytest.raises(ValueError):
        Jar("invalid")


def test_str():
    """Test string representation of cookies."""
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(2)
    assert str(jar) == "🍪🍪🍪"
    jar.withdraw(2)
    assert str(jar) == "🍪"


def test_deposit():
    """Test deposit method."""
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 3
    with pytest.raises(ValueError):
        jar.deposit(3)
    with pytest.raises(ValueError):
        jar.deposit(-1)
    with pytest.raises(ValueError):
        jar.deposit("a")


def test_withdraw():
    """Test withdraw method."""
    jar = Jar(5)
    jar.deposit(4)
    jar.withdraw(2)
    assert jar.size == 2
    with pytest.raises(ValueError):
        jar.withdraw(3)
    with pytest.raises(ValueError):
        jar.withdraw(-1)
    with pytest.raises(ValueError):
        jar.withdraw("a")
```

