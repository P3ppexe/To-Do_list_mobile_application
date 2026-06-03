import sqlite3

connection = sqlite3.connect("toDO_list.db")
cursor = connection.cursor()

cursor.execute('''
    DELETE FROM tasks_tbl WHERE task_id = 1;

''')