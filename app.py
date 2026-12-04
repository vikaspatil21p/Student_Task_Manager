from flask import Flask ,request,redirect,render_template,session
from db_config import get_db_connection
app = Flask(__name__)

app.secret_key = 'student_task_manager1'

# Login page

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        # Create database connection
        connection = get_db_connection()

        # Create cursor object
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT * FROM users
            WHERE username = %s AND password = %s
        """

        cursor.execute(query,(username, password))

        user = cursor.fetchone()

        cursor.close()

        connection.close()

        # Check if user is authenticated
        if user:

            session['user_id'] = user['user_id']
            session['full_name'] = user['full_name']

            # if user present in session redirect to the dashboard
            return redirect('/index')

        else:

            return render_template(
                'login.html',
                error='Invalid Username or Password'
            )

    return render_template(
        'login.html',
        error=None
    )


# Logout Page
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')


# Dashboard (home page)
@app.route('/index')
def home():
    if 'user_id' not in session:
        return redirect('/login')

    # Create database connection
    connection=get_db_connection()

    #
    cursor=connection.cursor()

    # total students 

    cursor.execute(
        "SELECT COUNT(*) FROM students"
        )

    total_students=cursor.fetchone()[0]

    #total tasks
    cursor.execute(
        "SELECT COUNT(*) FROM tasks"
        )
    total_tasks=cursor.fetchone()[0]

    #total attendance records
    cursor.execute(
        "SELECT COUNT(*) FROM attendance"
        )
    total_attendance=cursor.fetchone()[0]

    #total assignments
    cursor.execute(
        "SELECT COUNT(*) FROM student_task"
        )
    total_assignments=cursor.fetchone()[0]

    # Close Connection
    cursor.close()
    connection.close()

    return render_template(
        'index.html',
        total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments
    )

    
# Add Students page
@app.route('/addstudents', methods=['GET', 'POST'])
def addstudents():
    if 'user_id' not in session:

        return redirect('/login')
    
    if request.method=='POST':
        first_name=request.form['first_name']
        last_name=request.form['last_name']
        gender=request.form['gender']
        mobile_no=request.form['mobile_no']
        course_name=request.form['course_name']
        email=request.form['email']
        
        connection=get_db_connection()
        
        cursor=connection.cursor()
        
        query="""
        INSERT INTO students (
            first_name,
            last_name,
            gender,
            mobile_no,
            course_name,
            email,
            admission_date
        ) 
        VALUES (%s, %s, %s, %s, %s, %s,CURDATE())
        """
        cursor.execute(
            query,
            (
                first_name,
                last_name,
                gender,
                mobile_no,
                course_name,
                email
            )
        )
        connection.commit()
        cursor.close()
        connection.close()
        return redirect('/students')
    
    return render_template(
        'addstudents.html'
        )
    
#Students page
@app.route('/students')
def students():
    if 'user_id' not in session:

        return redirect('/login')
    
    connection=get_db_connection()
    
    cursor=connection.cursor(dictionary=True)
    
    query="SELECT * FROM students"
    
    cursor.execute(query)
    
    student_list=cursor.fetchall()
    
    cursor.close()
    
    connection.close()
    
    return render_template(
        'students.html',
        students=student_list
    )

# Edit Student page
@app.route('/edit_students/<int:student_id>', methods=['GET', 'POST'])
def edit_students(student_id):
    if 'user_id' not in session:

        return redirect('/login')
    
    # Create database connection
    connection = get_db_connection()
    
    # Create Cursor object
    cursor = connection.cursor(dictionary=True)
    
    # Check form submission
    if request.method == 'POST':
        
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_no = request.form['mobile_no']
        course_name = request.form['course_name']
        email = request.form['email']
        
        # SQL Update query
        query = """
        UPDATE students
        SET first_name = %s,
            last_name = %s,
            gender = %s,
            mobile_no = %s,
            course_name = %s,
            email = %s
        WHERE student_id = %s
        """
        
        # Execute query
        cursor.execute(
            query,
            (
                first_name,
                last_name,
                gender,
                mobile_no,
                course_name,
                email,
                student_id
            )
        )
        
        # Save changes
        connection.commit()
        
        # Close Connection
        cursor.close()
        
        connection.close()
        
        # Redirect to students list
        return redirect('/students')
    
    # Fetch existing student data 
    query="""
          SELECT * FROM students WHERE student_id = %s
    """
    # Execute query
    cursor.execute(query, (student_id,))
    
    # Fetch single student
    student=cursor.fetchone()
    
    # Close Database Connection
    cursor.close()
    connection.close()
    
    return render_template(
        'edit_students.html',
        student=student
    )

# Delete Student
@app.route('/delete_students/<int:student_id>')
def delete_students(student_id):
    if 'user_id' not in session:

        return redirect('/login')

    # Create database connection
    connection = get_db_connection()

    # Create Cursor object
    cursor = connection.cursor()

    # SQL Delete query
    query="""
         DELETE FROM students
         WHERE student_id = %s
    """
    # Execute query
    cursor.execute(query, (student_id,))

    # Save changes
    connection.commit()

    # Close Connection
    cursor.close()

    connection.close()

    # Redirect to students list Page
    return redirect('/students')

# Attendance page
@app.route('/attendance', methods=['GET', 'POST'])
def attendance():

    if 'user_id' not in session:

        return redirect('/login')
    
    # Create database connection
    connection = get_db_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Store attendance details in the table 
    if request.method == 'POST':
        # Get form data
        student_id = request.form['student_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status'] 
        remarks = request.form['remarks']

        # SQL Insert query to add attendance details

        query = """
            INSERT INTO attendance
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES
            (%s, %s, %s, %s)
        """

        # Execute query
        cursor.execute(
            query,
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
        )

        # save changes
        connection.commit()

        # Redirect page
        return redirect('/attendance_reports')

    # Fetch All students names in the select student element
    query = """
        SELECT * FROM students
        ORDER BY first_name ASC
    """

    # Execute query
    cursor.execute(query)

    # Fetch students
    student_list = cursor.fetchall()

    # Close connection
    cursor.close()

    connection.close()

    # Load page
    return render_template(
        'attendance.html',
        students=student_list
    )

# Attendance Report page
@app.route('/attendance_reports')
def attendance_reports():

    if 'user_id' not in session:

        return redirect('/login')

    # Create database connection
    connection = get_db_connection()

    # Create Cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL query with INNER JOIN
    
    query="""
        SELECT 
            attendance.attendance_id,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks,

            students.first_name,
            students.last_name,
            students.course_name

        FROM attendance

        INNER JOIN students
            ON attendance.student_id=students.student_id

        ORDER BY attendance.attendance_id DESC

     """

    # Execute query
    cursor.execute(query)

    #Fetch records
    attendance_list=cursor.fetchall()

    # Close Connection
    cursor.close()

    connection.close()

    #Load report page
    return render_template(
            'attendance_reports.html',
            attendance_records=attendance_list
    )  

# Add Task page
@app.route('/add_tasks',methods=['GET','POST'])
def add_tasks():
    if 'user_id' not in session:

        return redirect('/login')
    #Save Task
    if request.method=='POST':

        # Get Form data
        task_name = request.form['task_name']
        task_description = request.form['task_description']
        due_date = request.form['due_date']
        maximum_marks =request.form['maximum_marks']

        # Create Database connection
        connection=get_db_connection()

        # Create Cursor Object
        cursor = connection.cursor(dictionary=True)

        #SQL INSERT Query
        query="""
            INSERT INTO tasks
            (

                task_name,
                task_description,
                due_date,
                maximum_marks
            )
            VALUES
            (%s,%s,%s,%s)
        """

        # Execute query
        cursor.execute(
            
            query,
            
            (
                
                task_name,
                task_description,
                due_date,
                maximum_marks,
                        
            )
            
        )
       
        
        connection.commit()
        # Close Connection
        cursor.close()
        
        connection.close()

        return redirect("/tasks")
        
    #Load report page
    return render_template(

        'add_tasks.html',
    )  
        

# Task page
@app.route('/tasks')
def tasks():
    if 'user_id' not in session:

        return redirect('/login')
    
        
    # Create database connection
    connection = get_db_connection()
    
    # Create Cursor object
    cursor = connection.cursor(dictionary=True) 

        
    query="""
        SELECT * FROM tasks
        ORDER BY task_id DESC
    """
        
    cursor.execute(query)

    task_list=cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
        'tasks.html',
        tasks=task_list
    )

#Assign Task to the Student
@app.route('/assign_task',methods=['GET','POST'])
def assign_task():
    if 'user_id' not in session:

        return redirect('/login')
    # Create database connection
    connection=get_db_connection()
    
    cursor=connection.cursor(dictionary=True)
    
    # Save Assignment
    if request.method=="POST":
        
        # Get form data
        student_id=request.form['student_id']
        task_id=request.form['task_id']
        submission_status=request.form['submission_status']
        marks_obtained=request.form['marks_obtained']
        remarks=request.form['remarks']
        
        # SQL Query
        query="""
            INSERT INTO student_task
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks,
                submission_date
            )
            VALUES
            (%s,%s,%s,%s,%s,CURDATE())
        """
        
        cursor.execute(
            query,
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks
                
            )
           
        )
        connection.commit()
        
        return redirect('/student_task')
    # Fetch Students
    cursor.execute("""
        SELECT * FROM students
        ORDER BY first_name ASC
    """)
    
    student_list=cursor.fetchall()
    
    # Fetch tasks
    cursor.execute("""
        SELECT * FROM tasks
        ORDER BY task_name ASC
    """)
    
    task_list=cursor.fetchall()
    
    cursor.close()
    
    connection.close()
    
    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )
    
# Student Task Report
@app.route('/student_task')
def student_task():
    if 'user_id' not in session:
        return redirect('/login')

    connection=get_db_connection()
    
    cursor=connection.cursor(dictionary=True)
    
    # SQL Query with multiple joins
    query="""
        SELECT 
            student_task.student_task_id,
            student_task.submission_status,
            student_task.marks_obtained,
            student_task.submission_date,
            student_task.remarks,
            
            students.first_name,
            students.last_name,
            
            tasks.task_name,
            tasks.maximum_marks
            
        FROM student_task
        
        INNER JOIN students
        
            ON student_task.student_id=students.student_id
            
        INNER JOIN tasks
    
            ON student_task.task_id=tasks.task_id
            
        ORDER BY student_task.student_task_id DESC   
    """
    
    cursor.execute(query)
    
    task_records=cursor.fetchall()
    
    cursor.close()
    connection.close()
    
    return render_template(
        'student_task.html',
        task_records=task_records
    )
    

# Attendance summary report
@app.route('/attendance_summary')
def attendance_summary():
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection=get_db_connection()

    #create cursor object
    cursor=connection.cursor(dictionary=True)

    # SQL Query for attendance with aggregate functions
    query="""
        SELECT
            attendance.attendance_date,
            
            COUNT(attendance_id) AS total_records,

            SUM(
                CASE 
                    WHEN attendance_status='Present'
                    THEN 1 
                    ELSE 0 
                END
            )AS total_present,


            SUM(
                CASE 
                    WHEN attendance_status='Absent'
                    THEN 1 
                    ELSE 0 
                END
            )AS total_absent,

            SUM(
                CASE 
                    WHEN attendance_status='Leave'
                    THEN 1 
                    ELSE 0 
                END
            )AS total_leave

            FROM attendance

            GROUP BY attendance_date

            ORDER BY attendance_date DESC
    """

    cursor.execute(query)

    attendance_summary_records =cursor.fetchall()


    cursor.close()

    connection.close()


    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records
    )

# Student Performance Report
@app.route('/performance_report')
def performance_report():

    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection=get_db_connection()

    #create cursor object
    cursor=connection.cursor(dictionary=True)

    # SQL Query with group by and aggregate functions
    query="""
        select
            students.student_id,  
            students.first_name,
            students.last_name,
            students.course_name,  

            COUNT(student_task.student_task_id) AS total_tasks,

            SUM(student_task.marks_obtained) AS total_marks,

            AVG(student_task.marks_obtained) AS average_marks,

            SUM(
                CASE 
                    WHEN submission_status='Submitted'
                    THEN 1 
                    ELSE 0 
                END
            )AS submitted_tasks

        FROM students

        LEFT JOIN student_task
            ON students.student_id=student_task.student_id   

        GROUP BY 
            students.student_id,    
            students.last_name,
            students.course_name

        ORDER BY total_marks DESC
    """
    
    cursor.execute(query)

    #Fetch records
    performance_records = cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
        'performance_report.html',
        performance_records=performance_records
    )    


# Default home page
@app.route('/')
def default():
    return redirect('/login')

  
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5007, debug=True)                                                  