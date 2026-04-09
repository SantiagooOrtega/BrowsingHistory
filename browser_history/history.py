"""
Browser History Manager - Doubly Linked List Implementation
Case study: Web browser back/forward navigation system
"""

from datetime import datetime


class HistoryNode:
    """Represents a single page visit in the browser history."""

    def __init__(self, url: str, title: str, timestamp: str = None):
        self.url = url
        self.title = title
        self.timestamp = timestamp or datetime.now().strftime("%H:%M:%S")
        self.prev: "HistoryNode | None" = None
        self.next: "HistoryNode | None" = None

    def to_dict(self) -> dict:
        return {
            "url": self.url,
            "title": self.title,
            "timestamp": self.timestamp,
        }


class BrowserHistory:
    """
    Doubly linked list that manages browser navigation history.
    Supports forward/back navigation and history trimming on new visits.
    """

    def __init__(self):
        self._head: HistoryNode | None = None
        self._tail: HistoryNode | None = None
        self._current: HistoryNode | None = None
        self._size: int = 0

    # ------------------------------------------------------------------
    # Core navigation methods
    # ------------------------------------------------------------------

    def visit(self, url: str, title: str) -> dict:
        """
        Visit a new page. Any forward history beyond the current node
        is discarded, mirroring real browser behavior.
        """
        # Drop all nodes ahead of the current position
        if self._current and self._current.next:
            self._trim_forward()

        node = HistoryNode(url, title)

        if self._head is None:
            self._head = node
            self._tail = node
        else:
            node.prev = self._current
            self._current.next = node
            self._tail = node

        self._current = node
        self._size += 1
        return self._state()

    def back(self) -> dict:
        """Move one step backward in history."""
        if not self.can_go_back():
            return self._state(error="No previous page available.")
        self._current = self._current.prev
        return self._state()

    def forward(self) -> dict:
        """Move one step forward in history."""
        if not self.can_go_forward():
            return self._state(error="No next page available.")
        self._current = self._current.next
        return self._state()

    # ------------------------------------------------------------------
    # Query helpers
    # ------------------------------------------------------------------

    def can_go_back(self) -> bool:
        return self._current is not None and self._current.prev is not None

    def can_go_forward(self) -> bool:
        return self._current is not None and self._current.next is not None

    def get_full_history(self) -> list[dict]:
        """Return all nodes from head to tail with a flag for the current node."""
        result = []
        node = self._head
        while node:
            entry = node.to_dict()
            entry["is_current"] = node is self._current
            result.append(entry)
            node = node.next
        return result

    def get_back_stack(self) -> list[dict]:
        """Return pages behind the current position (oldest first)."""
        result = []
        node = self._current.prev if self._current else None
        while node:
            result.insert(0, node.to_dict())
            node = node.prev
        return result

    def get_forward_stack(self) -> list[dict]:
        """Return pages ahead of the current position."""
        result = []
        node = self._current.next if self._current else None
        while node:
            result.append(node.to_dict())
            node = node.next
        return result

    def clear(self) -> dict:
        """Wipe the entire history."""
        self._head = None
        self._tail = None
        self._current = None
        self._size = 0
        return self._state()

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _trim_forward(self) -> None:
        """Remove all nodes after _current and update _tail and _size."""
        node = self._current.next
        while node:
            nxt = node.next
            node.prev = None
            node.next = None
            self._size -= 1
            node = nxt
        self._current.next = None
        self._tail = self._current

    def _state(self, error: str = None) -> dict:
        """Build the full state snapshot sent to the frontend."""
        return {
            "current": self._current.to_dict() if self._current else None,
            "can_go_back": self.can_go_back(),
            "can_go_forward": self.can_go_forward(),
            "back_stack": self.get_back_stack(),
            "forward_stack": self.get_forward_stack(),
            "full_history": self.get_full_history(),
            "total_pages": self._size,
            "error": error,
        }
