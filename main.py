from flask import Flask, request, redirect, render_template
import sqlite3

app = Flask(__name__) # this initializes the Flask server 

def save_task(title,desc):
    connection = sqlite3.connect("toDo_list.db") #connecting to the database
    cursor = connection.cursor() # A cursor is a tool which allows python to perform SQL queries onto the DB
    try:
        cursor.execute('''
            INSERT INTO tasks_tbl (task_name,task_desc)
            VALUES(?,?)  
        ''',(title,desc)) #The ?? are a safety fuinctionality of SQLite, they act as a placeholder for data and make sure that whatever is saved is NOT executed as code but just saved as a String
        connection.commit()
    except sqlite3.Error as error:
        print(f"An ERROR occured {error}")
    finally:
        connection.close() #closing the connection with the db


@app.route("/",methods=["POST","GET"])
def index():
    conncection = sqlite3.connect("toDo_list.db")
    cursor = conncection.cursor()

    cursor.execute("SELECT task_id,task_name,task_desc FROM tasks_tbl")
    all_tasks = cursor.fetchall() #This returns all the records as tuples E.g (value1,value2)
    conncection.close()

    return render_template("index.html",tasks=all_tasks) #we do not need the templates path as FLASK automatically looks inside the folder named templates
    # amd we return the tasks as an argument


@app.route("/completed_tasks_page",methods=["POST"])
def completed_task_page():
    connection = sqlite3.connect("toDo_list.db")
    cursor = connection.cursor()

    cursor.execute('''
        SELECT task_id,completed_task_name,completed_task_desc FROM completedTasks_tbl
''')
    
    all_completed_tasks = cursor.fetchall()
    connection.close()
    return render_template("completed.html",completed_tasks = all_completed_tasks)





@app.route("/add_task",methods=["POST"])
def save_Newtask():
    print("Accessing DATA")
    task_title = request.form.get("newTask_title") #gets the value from the form using the "name" attribute of the input
    task_description = request.form.get("newTask_desc")

    print("DATA RECIEVED")

    if task_title and task_description: #if they are not empty
        print("DATA ARE NOT NULL")
        save_task(task_title,task_description)
        print("SHIT WAS SAVED")
    return redirect("/")



def delete_task(task_id):
    conncection = sqlite3.connect("toDo_list.db")
    cursor = conncection.cursor()

    cursor.execute('''
        DELETE FROM tasks_tbl
            WHERE task_id = ?
''',[task_id])
    
    conncection.commit()
    conncection.close()


@app.route("/delete_task",methods=["POST"]) #This rote will manage the removal of tasks
def remove_task():
    id_to_delete = request.form.get("idToDelete") # getting the delete ID from the form
    print("ID FETCHED")
    if id_to_delete: #if the ID is not empty 
        delete_task(task_id=id_to_delete) #calling the functions which executes the SQL script
        print("DELETED")
    else:
        print("ID was not fetched properly")
    return redirect("/")



def complete_task(task_id,task_name,task_desc):
    connection = sqlite3.connect("toDo_list.db")
    cursor = connection.cursor()

    cursor.execute('''
        INSERT INTO completedTasks_tbl(task_id,completed_task_name,completed_task_desc)   
            VALUES (?,?,?)
''',[task_id,task_name,task_desc])
    connection.commit()
    connection.close

@app.route("/complete_task",methods=["POST"])
def save_completedTask(): # This function will save the completed task into the completed table and  delete the record from the tasks table
    completed_task_id = request.form.get("idToSave") #getting the value of the hidden input using its name
    completed_task_name = request.form.get("nameToSave")
    completed_task_desc = request.form.get("descToSave")

    if completed_task_id: #if not null
        complete_task(completed_task_id,completed_task_name,completed_task_desc)
        print("SAVED SUCCESSFULLY")
        delete_task(completed_task_id)
    else:
        print("ID was not detected")
    return redirect("/")












app.run(host="0.0.0.0",port=8000 ,debug=True) # this allows the Iphone to connect to the server by using the Host address (Desktop IP)





