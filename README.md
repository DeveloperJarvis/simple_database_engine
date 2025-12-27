# Simple Database Engine

**Library:** `simple_database_engine`
**Author:** Developer Jarvis (Pen Name)
**License:** GNU General Public License v3.0 or later
**Contact:** [GitHub](https://github.com/DeveloperJarvis)

---

## **Overview**

`simple_database_engine` is a lightweight Python library that provides **CRUD operations** (Create, Read, Update, Delete) over a structured text file. It is designed for applications that require simple, file-based data storage without the overhead of a full-fledged database system.

The engine supports:

- Persistent storage using JSON or CSV files.
- In-memory indexing for faster lookups.
- Flexible filtering for read, update, and delete operations.
- Simple file-based transaction handling.

---

## **Project Structure**

```md
simple_database_engine/
│
├── database.py
├── parser.py
├── indexer.py
├── utils.py
├── exceptions.py
│
├── data/
│ └── test_db.json
│
├── tests/
│ ├── test_create.py
│ ├── test_read.py
│ ├── test_update.py
│ └── test_delete.py
│
├── README.md
└── LICENSE
```

## **Features**

- **File-based persistence:** Stores structured data in a human-readable text file.
- **CRUD operations:** Easily create, read, update, and delete records.
- **Indexing:** Optional in-memory indexes for efficient queries.
- **Custom filtering:** Read, update, or delete records based on custom conditions.
- **Extensible design:** Modular parser, indexer, and utility modules.

---

## **Installation**

```bash
git clone https://github.com/DeveloperJarvis/simple_database_engine.git
cd simple_database_engine
pip install -r requirements.txt
```

> No external dependencies are strictly required; Python 3.x is sufficient.

---

## **Usage**

### **Initialize Database**

```python
from database import SimpleDatabase

db = SimpleDatabase(file_path="data.json")
```

### **Create Record**

```python
record = {"id": 1, "name": "Alice", "age": 25}
db.create(record)
```

### **Read Records**

```python
all_records = db.read()
filtered_records = db.read(filter_fn=lambda r: r["age"] > 20)
```

### **Update Records**

```python
db.update(
    filter_fn=lambda r: r["id"] == 1,
    updates={"age": 26}
)
```

### **Delete Records**

```python
db.delete(filter_fn=lambda r: r["id"] == 1)
```

---

## **File Format**

The engine supports structured text files. Example **JSON**:

```json
[
  { "id": 1, "name": "Alice", "age": 25 },
  { "id": 2, "name": "Bob", "age": 30 }
]
```

Optional in-memory **indexing** improves read performance:

```python
index = {
    "id": {1: 0, 2: 1}  # Maps record ID to list position
}
```

---

## **Modules**

- `database.py` – Main CRUD interface.
- `parser.py` – Serialize/deserialize structured files.
- `indexer.py` – Optional in-memory indexing.
- `utils.py` – Helper functions for validation and data handling.

---

## **Error Handling**

- **File not found:** Automatically creates a new database file.
- **Invalid record schema:** Raises `ValueError`.
- **Duplicate key conflicts:** Raises `KeyError`.
- **I/O errors:** Propagated to the caller.

---

## **License**

This project is licensed under the **GNU General Public License v3.0 or later**. See [LICENSE](https://www.gnu.org/licenses/) for details.
