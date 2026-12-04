CREATE DATABASE student_task_manager1;
USE student_task_manager1;

create table students
(
student_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mobile_no varchar(20),
email varchar(20),
course_name varchar(20),
admission_date date
);

insert into students
(
first_name,
last_name,
gender,
mobile_no,
email,
course_name,
admission_date
)
values
(
'Vikas',
'Patil',
'Male',
'9423307627',
'vikaspatil@gmail.com',
'Python',
curdate()

);


insert into students
(
first_name,
last_name,
gender,
mobile_no,
email,
course_name,
admission_date
)
values
(
'Siddhi',
'Borage',
'Fenale',
'9423307648',
'siddhi@gmail.com',
'Java',
curdate()

);
create table attendance
(
  attendance_id int primary key auto_increment,
  student_id int,
  attendance_date date,
  attendance_status varchar(20),
  remarks text,
  foreign key(student_id)
  references students(student_id)
);
create table tasks
(
	task_id int auto_increment primary key,
    task_name varchar(100) not null,
    due_date date,
    maximum_marks int not null default 100,
    task_description text
);




create table student_task
(
	student_task_id int primary key auto_increment,
    student_id int,
    task_id int,
    marks_obtained int,
    submission_date date,
    submission_status varchar(50),
    remarks text,
    foreign key (student_id)
    references students(student_id),
    foreign key (task_id)
    references tasks(task_id)
    );


create table users
(
	user_id int primary key auto_increment,
    username varchar(100),
    password varchar(100),
    full_name varchar(200)
);

insert into users
(
		username,
        password,
        full_name
)
values 
(
	'admin',
    'admin123',
    'System Administration'
);

show tables;


    
    