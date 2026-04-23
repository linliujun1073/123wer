from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# 数据库连接函数
def get_db_connection():
    import os
    db_path = os.path.join(os.path.dirname(__file__), 'student_management.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

# 用户登录接口
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password)).fetchone()
    conn.close()
    
    if user:
        return jsonify({'code': 200, 'message': '登录成功', 'token': 'test-token'})
    else:
        return jsonify({'code': 401, 'message': '用户名或密码错误'})

# 获取班级列表接口
@app.route('/classes', methods=['GET'])
def get_classes():
    conn = get_db_connection()
    classes = conn.execute('SELECT * FROM classes').fetchall()
    conn.close()
    
    classes_list = []
    for cls in classes:
        classes_list.append({
            'id': cls['id'],
            'class_name': cls['class_name'],
            'major': cls['major']
        })
    
    return jsonify({'code': 200, 'data': classes_list})

# 新增班级接口
@app.route('/classes', methods=['POST'])
def add_class():
    data = request.get_json()
    class_name = data.get('class_name')
    major = data.get('major')
    
    conn = get_db_connection()
    conn.execute('INSERT INTO classes (class_name, major) VALUES (?, ?)',
                 (class_name, major))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '新增成功'})

# 更新班级接口
@app.route('/classes/<int:id>', methods=['PUT'])
def update_class(id):
    data = request.get_json()
    class_name = data.get('class_name')
    major = data.get('major')
    
    conn = get_db_connection()
    conn.execute('UPDATE classes SET class_name = ?, major = ? WHERE id = ?',
                 (class_name, major, id))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '更新成功'})

# 删除班级接口
@app.route('/classes/<int:id>', methods=['DELETE'])
def delete_class(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM classes WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '删除成功'})

# 获取学生列表接口
@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    students = conn.execute('''
    SELECT s.*, c.class_name 
    FROM students s 
    LEFT JOIN classes c ON s.class_id = c.id
    ''').fetchall()
    conn.close()
    
    students_list = []
    for student in students:
        students_list.append({
            'id': student['id'],
            'student_id': student['student_id'],
            'name': student['name'],
            'age': student['age'],
            'gender': student['gender'],
            'major': student['major'],
            'class_id': student['class_id'],
            'class': student['class_name']
        })
    
    return jsonify({'code': 200, 'data': students_list})

# 新增学生接口
@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    student_id = data.get('student_id')
    name = data.get('name')
    age = data.get('age')
    gender = data.get('gender')
    major = data.get('major')
    class_id = data.get('class_id')
    
    conn = get_db_connection()
    conn.execute('''
    INSERT INTO students (student_id, name, age, gender, major, class_id) 
    VALUES (?, ?, ?, ?, ?, ?)
    ''', (student_id, name, age, gender, major, class_id))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '新增成功'})

# 更新学生接口
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()
    student_id = data.get('student_id')
    name = data.get('name')
    age = data.get('age')
    gender = data.get('gender')
    major = data.get('major')
    class_id = data.get('class_id')
    
    conn = get_db_connection()
    conn.execute('''
    UPDATE students SET student_id = ?, name = ?, age = ?, gender = ?, major = ?, class_id = ? 
    WHERE id = ?
    ''', (student_id, name, age, gender, major, class_id, id))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '更新成功'})

# 删除学生接口
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM students WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '删除成功'})

# 获取学生成绩列表接口
@app.route('/scores', methods=['GET'])
def get_scores():
    conn = get_db_connection()
    scores = conn.execute('''
    SELECT s.*, st.name, st.student_id 
    FROM scores s 
    LEFT JOIN students st ON s.student_id = st.id
    ''').fetchall()
    conn.close()
    
    scores_list = []
    for score in scores:
        scores_list.append({
            'id': score['id'],
            'student_id': score['student_id'],
            'student_name': score['name'],
            'course': score['course'],
            'score': score['score'],
            'semester': score['semester']
        })
    
    return jsonify({'code': 200, 'data': scores_list})

# 新增学生成绩接口
@app.route('/scores', methods=['POST'])
def add_score():
    data = request.get_json()
    student_id = data.get('student_id')
    course = data.get('course')
    score = data.get('score')
    semester = data.get('semester')
    
    conn = get_db_connection()
    conn.execute('''
    INSERT INTO scores (student_id, course, score, semester) 
    VALUES (?, ?, ?, ?)
    ''', (student_id, course, score, semester))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '新增成功'})

# 更新学生成绩接口
@app.route('/scores/<int:id>', methods=['PUT'])
def update_score(id):
    data = request.get_json()
    course = data.get('course')
    score = data.get('score')
    semester = data.get('semester')
    
    conn = get_db_connection()
    conn.execute('''
    UPDATE scores SET course = ?, score = ?, semester = ? 
    WHERE id = ?
    ''', (course, score, semester, id))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '更新成功'})

# 删除学生成绩接口
@app.route('/scores/<int:id>', methods=['DELETE'])
def delete_score(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM scores WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    return jsonify({'code': 200, 'message': '删除成功'})

# 获取学生统计接口
@app.route('/statistics', methods=['GET'])
def get_statistics():
    conn = get_db_connection()
    
    # 总学生数
    total = conn.execute('SELECT COUNT(*) FROM students').fetchone()[0]
    
    # 男生数
    male = conn.execute('SELECT COUNT(*) FROM students WHERE gender = ?', ('男',)).fetchone()[0]
    
    # 女生数
    female = conn.execute('SELECT COUNT(*) FROM students WHERE gender = ?', ('女',)).fetchone()[0]
    
    # 平均年龄
    avg_age = conn.execute('SELECT AVG(age) FROM students').fetchone()[0]
    
    # 专业分布
    major_distribution = conn.execute('SELECT major, COUNT(*) as count FROM students GROUP BY major').fetchall()
    distribution_list = []
    for item in major_distribution:
        distribution_list.append({'major': item['major'], 'count': item['count']})
    
    # 班级分布
    class_distribution = conn.execute('''
    SELECT c.class_name, COUNT(*) as count 
    FROM students s 
    LEFT JOIN classes c ON s.class_id = c.id 
    GROUP BY c.class_name
    ''').fetchall()
    class_list = []
    for item in class_distribution:
        class_list.append({'class_name': item['class_name'], 'count': item['count']})
    
    # 平均成绩
    avg_score = conn.execute('SELECT AVG(score) FROM scores').fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'code': 200,
        'data': {
            'total': total,
            'male': male,
            'female': female,
            'avg_age': avg_age,
            'major_distribution': distribution_list,
            'class_distribution': class_list,
            'avg_score': avg_score
        }
    })

# 根路径接口
@app.route('/', methods=['GET'])
def index():
    return jsonify({'code': 200, 'message': '学生信息管理系统后端服务运行正常'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)