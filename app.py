from flask import Flask,render_template,request,flash,redirect,url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "to_do_app" 

@app.route('/')
@app.route('/index')
def create_task():
    username = "Aravindan"
    return render_template("index.html",name=username)

@app.route('/task',methods=["GET","POST"])
def createTask():
    if request.method == "POST":
        with sqlite3.connect("tasks.db") as conn:
            cursor = conn.cursor()

            task_name = request.form["task_name"]
            task_desc = request.form["task_desc"]
            deadline_date = request.form["deadline_date"]
            task_status_code = "PROG" #intial status for the tasks
            status_name_sql = f"""
                select lookup_code_value from lookup_types lt,lookup_codes lc 
                where lt.id = lc.lookup_type_id 
                and lt.lookup_type = ?
                and lc.lookup_code = ?
                """
            cursor.execute(status_name_sql,("TASK_STATUS",task_status_code))
            row=cursor.fetchone()
            if row is None:
                return "Invalid task Status", 400
            task_status_value = row[0]
            create_task_sql = """
                insert into tasks_main(
                task_name,
                task_desc,
                task_status_code,
                task_status_value,
                deadline_date,
                creation_date
                )
                values
                (
                ?,
                ?,
                ?,
                ?,
                ?,
                DATE('now')
                )
                """
            cursor.execute(create_task_sql,(task_name,task_desc,task_status_code,task_status_value,deadline_date))

            conn.commit()

        flash("Task Created Successfully")
        return redirect(url_for("createTask"))
    
    return render_template("tasks.html")

if __name__ == "__main__":
    app.run(debug=True)


