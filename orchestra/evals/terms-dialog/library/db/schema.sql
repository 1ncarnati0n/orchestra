CREATE TABLE loans (
  id INTEGER PRIMARY KEY,
  reader_name TEXT NOT NULL,
  due_on DATE NOT NULL,
  returned_on DATE,
  penalty INTEGER NOT NULL DEFAULT 0
);
