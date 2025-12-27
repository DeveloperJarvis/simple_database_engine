# **Low-Level Design (LLD)** for a **Simple Database Engine** in Python

## **1. Overview**

**Goal:**
Implement a simple, file-based database engine that supports:

- Create, Read, Update, Delete (CRUD) operations.
- Efficient indexing for faster lookups.
- File-based persistence (structured text file like JSON or CSV).

**Skills involved:**
Parsing, indexing, file I/O, data validation.

---

## **2. Components / Modules**

### **2.1 database.py**

- **Responsibilities:**
  Main interface for CRUD operations.
- **Classes / Methods:**

| Class            | Methods                                      | Description                                                   |
| ---------------- | -------------------------------------------- | ------------------------------------------------------------- |
| `SimpleDatabase` | `__init__(file_path: str)`                   | Initialize DB, load file, create index if exists.             |
|                  | `create(record: dict)`                       | Add a new record, update file and index.                      |
|                  | `read(filter_fn: Callable = None)`           | Return records matching filter function; if None, return all. |
|                  | `update(filter_fn: Callable, updates: dict)` | Update matching records, persist changes.                     |
|                  | `delete(filter_fn: Callable)`                | Delete matching records, persist changes.                     |
|                  | `_load_file()`                               | Internal: read the text file and parse into memory.           |
|                  | `_save_file()`                               | Internal: serialize memory to file.                           |
|                  | `_build_index()`                             | Optional: build in-memory index for faster lookups.           |

---

### **2.2 parser.py**

- **Responsibilities:**
  Handle serialization and deserialization of structured text.
- **Classes / Methods:**

| Class    | Methods                    | Description                                                    |
| -------- | -------------------------- | -------------------------------------------------------------- |
| `Parser` | `serialize(records: list)` | Convert in-memory data into text format (JSON/CSV).            |
|          | `deserialize(text: str)`   | Convert text file content into in-memory data (list of dicts). |

---

### **2.3 indexer.py**

- **Responsibilities:**
  Optional in-memory indexing for faster read queries.
- **Classes / Methods:**

| Class     | Methods                                | Description                                           |
| --------- | -------------------------------------- | ----------------------------------------------------- |
| `Indexer` | `build_index(records: list, key: str)` | Build index mapping `key` values to record positions. |
|           | `query_index(value)`                   | Return matching record positions using index.         |
|           | `update_index(record)`                 | Update index after CRUD operations.                   |
|           | `delete_from_index(record)`            | Remove record from index after deletion.              |

---

### **2.4 utils.py**

- **Responsibilities:**
  Common helper functions.
- Examples:

  - `validate_record(schema: dict, record: dict)`
  - `deep_copy_record(record: dict)`

---

## **3. File Structure / Format**

- **File Type:** JSON (for structured key-value storage) or CSV (for tabular).
- **Example JSON format:**

```json
[
  { "id": 1, "name": "Alice", "age": 25 },
  { "id": 2, "name": "Bob", "age": 30 }
]
```

- **Index Example (optional in-memory):**

```python
index = {
    "id": {1: 0, 2: 1}  # record ID -> list position in memory
}
```

---

## **4. CRUD Operations Flow**

### **4.1 Create**

1. Validate record.
2. Append to in-memory list.
3. Update index.
4. Serialize and save to file.

### **4.2 Read**

1. If filter function is provided, filter in-memory records.
2. Optionally use index for fast lookup by key.
3. Return results.

### **4.3 Update**

1. Find matching records (filter function or index).
2. Update fields in memory.
3. Update index if key fields changed.
4. Save file.

### **4.4 Delete**

1. Find matching records (filter function or index).
2. Remove from memory.
3. Update index.
4. Save file.

---

## **5. Error Handling**

- File not found → create empty database.
- Invalid record schema → raise `ValueError`.
- Duplicate key (if primary key exists) → raise `KeyError`.
- I/O errors → propagate or log.

---

## **6. Optional Enhancements**

- **Transaction support:** batch multiple operations before writing to file.
- **Concurrency:** file locks to prevent race conditions.
- **Multiple tables:** separate files per table.
- **Query optimization:** maintain multiple indexes.

---

## **7. Sample Class Diagram**

```
+-----------------+
| SimpleDatabase  |
+-----------------+
| - records: list |
| - indexer: Indexer |
|-----------------|
| + create(record) |
| + read(filter_fn)|
| + update(filter_fn, updates)|
| + delete(filter_fn)|
+-----------------+

         uses
          |
          v
+-----------------+
|     Indexer     |
+-----------------+
| - index: dict   |
|-----------------|
| + build_index() |
| + query_index() |
| + update_index()|
| + delete_from_index() |
+-----------------+

         uses
          |
          v
+-----------------+
|     Parser      |
+-----------------+
| + serialize()   |
| + deserialize() |
+-----------------+
```

---

This LLD sets you up for a **file-based CRUD database engine** in Python, with modular design, indexing support, and structured text persistence.
