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
