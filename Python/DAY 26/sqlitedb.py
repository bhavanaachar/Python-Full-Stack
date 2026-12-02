import sqlite3

conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        grade TEXT
    )
""")

cur.executemany(
    "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
    [("Asha", 16, "A"), ("Ravi", 17, "B"), ("Meena", 15, "A")]
)
conn.commit()

cur.execute("SELECT * FROM students")
for row in cur.fetchall():
    print(row)

conn.close()

#(1, 'Asha', 16, 'A')
#(2, 'Ravi', 17, 'B')
#(3, 'Meena', 15, 'A')
