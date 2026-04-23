import sqlite3
import os

# 连接到SQLite数据库
db_path = os.path.join(os.path.dirname(__file__), 'student_management.db')
print(f"Database path: {db_path}")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 创建用户表
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
''')

# 创建班级表
cursor.execute('''
CREATE TABLE IF NOT EXISTS classes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_name TEXT NOT NULL UNIQUE,
    major TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')

# 创建学生表
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    gender TEXT NOT NULL,
    major TEXT NOT NULL,
    class_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (class_id) REFERENCES classes (id)
)
''')

# 创建成绩表
cursor.execute('''
CREATE TABLE IF NOT EXISTS scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    course TEXT NOT NULL,
    score INTEGER NOT NULL,
    semester TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students (id)
)
''')

# 插入默认用户数据
cursor.execute('''
INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)
''', ('admin', 'admin123'))

# 插入默认班级数据
classes_data = [
    ('计科1班', '计算机科学与技术'),
    ('计科2班', '计算机科学与技术'),
    ('软工1班', '软件工程'),
    ('软工2班', '软件工程'),
    ('数科1班', '数据科学与大数据技术')
]

cursor.executemany('''
INSERT OR IGNORE INTO classes (class_name, major) VALUES (?, ?)
''', classes_data)

# 插入默认学生数据
students_data = [
    ('2024001', '张三', 18, '男', '计算机科学与技术', 1),
    ('2024002', '李四', 19, '女', '软件工程', 4),
    ('2024003', '王五', 18, '男', '数据科学与大数据技术', 5),
    ('2024004', '赵六', 20, '女', '计算机科学与技术', 2),
    ('2024005', '钱七', 19, '男', '软件工程', 3)
]

cursor.executemany('''
INSERT OR IGNORE INTO students (student_id, name, age, gender, major, class_id) VALUES (?, ?, ?, ?, ?, ?)
''', students_data)

# 插入默认成绩数据
scores_data = [
    (1, '高等数学', 95, '2024-2025第一学期'),
    (1, '大学英语', 88, '2024-2025第一学期'),
    (1, '计算机基础', 92, '2024-2025第一学期'),
    (2, '高等数学', 90, '2024-2025第一学期'),
    (2, '大学英语', 95, '2024-2025第一学期'),
    (2, '计算机基础', 85, '2024-2025第一学期'),
    (3, '高等数学', 85, '2024-2025第一学期'),
    (3, '大学英语', 90, '2024-2025第一学期'),
    (3, '计算机基础', 95, '2024-2025第一学期'),
    (4, '高等数学', 92, '2024-2025第一学期'),
    (4, '大学英语', 85, '2024-2025第一学期'),
    (4, '计算机基础', 90, '2024-2025第一学期'),
    (5, '高等数学', 88, '2024-2025第一学期'),
    (5, '大学英语', 92, '2024-2025第一学期'),
    (5, '计算机基础', 87, '2024-2025第一学期')
]

cursor.executemany('''
INSERT OR IGNORE INTO scores (student_id, course, score, semester) VALUES (?, ?, ?, ?)
''', scores_data)

# 提交事务
conn.commit()

# 关闭连接
conn.close()

print("数据库初始化完成！")