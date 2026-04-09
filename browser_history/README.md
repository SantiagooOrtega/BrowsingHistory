# Browser History Manager
## Doubly Linked List — Case Study
**Data Structures · Fourth Semester · Universidad Cooperativa de Colombia**

---

## Case Study Description

A web browser's back/forward navigation is one of the most intuitive real-world
applications of a doubly linked list. Each visited page is a node that holds a
pointer to the previous page and the next page. When the user visits a new URL,
any forward history is discarded — exactly as real browsers behave.

---

## Project Structure

```
browser_history/
├── history.py          # HistoryNode + BrowserHistory (pure Python, OOP)
├── app.py              # Flask REST API
├── requirements.txt
└── static/
    └── index.html      # Frontend (HTML/CSS/JS, no framework)
```

---

## How the Doubly Linked List is Used

| Action  | List operation |
|---------|---------------|
| Visit   | Append node after current, trim forward nodes |
| Back    | Move current pointer to current.prev |
| Forward | Move current pointer to current.next |
| Clear   | Reset head, tail, current to None |

---

## Run Instructions

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the server
python app.py

# 3. Open in browser
http://localhost:5000
```

---

## Key Design Decisions

- `HistoryNode` encapsulates URL, title, timestamp, and prev/next pointers.
- `BrowserHistory` owns all mutation logic — the frontend never touches nodes directly.
- `visit()` trims forward nodes before inserting, preventing stale history.
- All API responses return a complete state snapshot, keeping the frontend stateless.
