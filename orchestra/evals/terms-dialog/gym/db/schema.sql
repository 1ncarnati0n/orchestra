CREATE TABLE memberships (
  id INTEGER PRIMARY KEY,
  member_name TEXT NOT NULL,
  ends_on DATE NOT NULL,
  freeze_from DATE,
  freeze_until DATE
);
