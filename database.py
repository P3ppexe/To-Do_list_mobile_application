# in here we are gonna use sqlite library, this is used for python to communicate and act as a bridge to SQLite
# SQLite is a very light version of SQL which runs databases without requiring a server, which makes it ideal for small applications
import sqlite3

connection = sqlite3.connect("toDo_list.db") #this connects python with the database, if it doesnot exist it creates it
cursor = connection.cursor() # A cursor is a tool which allows python to operate the db, allowing the execution of SQL queries
connection.execute("PRAGMA foreign_keys = ON;") #here we are telling SQLite to enable the use of Foreign keys, as by default this setting is switched off therefore ignoring the foreign key constraint

cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks_tbl(
        task_id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_name TEXT NOT NULL,
        task_desc TEXT NOT NULL
        
        
        )
''')

cursor.executescript('''
               
    CREATE TABLE IF NOT EXISTS completedTasks_tbl(
        entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER,
        completed_task_name TEXT NOT NULL,
        completed_task_desc TEXT NOT NULL,
        FOREIGN KEY(task_id) REFERENCES tasks_tbl(task_id)
    )

''')

connection.commit()
