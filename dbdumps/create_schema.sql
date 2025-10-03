-- 1. students
CREATE TABLE students (
    student_id VARCHAR PRIMARY KEY,
    dob DATE,
    gender VARCHAR,
    nationality VARCHAR
);

-- 2. courses
CREATE TABLE courses (
    course_id VARCHAR PRIMARY KEY,
    title VARCHAR,
    ects INTEGER,
    duration_months INTEGER,
    start_date DATE,
    end_date DATE
);

-- 3. courses_tasks
CREATE TABLE courses_tasks (
    course_id VARCHAR,
    course_title VARCHAR,
    course_ects INTEGER,
    task_id VARCHAR,
    task_title VARCHAR,
    is_resource BOOLEAN,
    deadline DATE,
    weight NUMERIC,
    PRIMARY KEY (course_id, task_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

-- 4. activity_log
CREATE TABLE activity_log (
    student_id VARCHAR,
    course_id VARCHAR,
    task_id VARCHAR,
    action VARCHAR,
    timestamp TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id),
    FOREIGN KEY (course_id, task_id) REFERENCES courses_tasks(course_id, task_id)
);

-- 5. task_marks
CREATE TABLE task_marks (
    student_id VARCHAR,
    course_id VARCHAR,
    task_id VARCHAR,
    mark NUMERIC,
    weight NUMERIC,
    weighted NUMERIC,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id),
    FOREIGN KEY (course_id, task_id) REFERENCES courses_tasks(course_id, task_id)
);

-- 6. final_marks
CREATE TABLE final_marks (
    student_id VARCHAR,
    course_id VARCHAR,
    final_mark NUMERIC,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);
