<template>
  <div class="student-container">
    <div class="student-header">
      <el-button type="primary" @click="dialogVisible = true">新增学生</el-button>
      <el-input
        v-model="searchQuery"
        placeholder="搜索学生姓名或学号"
        style="width: 300px; margin-left: 20px"
        prefix-icon="el-icon-search"
      />
    </div>
    <el-table :data="filteredStudents" style="width: 100%">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="student_id" label="学号" />
      <el-table-column prop="name" label="姓名" />
      <el-table-column prop="age" label="年龄" width="80" />
      <el-table-column prop="gender" label="性别" width="80" />
      <el-table-column prop="major" label="专业" />
      <el-table-column prop="class" label="班级" />
      <el-table-column label="操作" width="180">
        <template #default="scope">
          <el-button type="primary" size="small" @click="handleEdit(scope.row)">编辑</el-button>
          <el-button type="danger" size="small" @click="handleDelete(scope.row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 新增/编辑对话框 -->
    <el-dialog
      :title="dialogTitle"
      v-model="dialogVisible"
      width="500px"
    >
      <el-form :model="form" :rules="rules" ref="formRef" label-width="80px">
        <el-form-item label="学号" prop="student_id">
          <el-input v-model="form.student_id" placeholder="请输入学号"></el-input>
        </el-form-item>
        <el-form-item label="姓名" prop="name">
          <el-input v-model="form.name" placeholder="请输入姓名"></el-input>
        </el-form-item>
        <el-form-item label="年龄" prop="age">
          <el-input type="number" v-model="form.age" placeholder="请输入年龄"></el-input>
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="form.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="专业" prop="major">
          <el-input v-model="form.major" placeholder="请输入专业"></el-input>
        </el-form-item>
        <el-form-item label="班级" prop="class_id">
          <el-select v-model="form.class_id" placeholder="请选择班级">
            <el-option
              v-for="cls in classes"
              :key="cls.id"
              :label="cls.class_name"
              :value="cls.id"
            />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">确定</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      students: [],
      classes: [],
      searchQuery: '',
      dialogVisible: false,
      dialogTitle: '新增学生',
      form: {
        id: '',
        student_id: '',
        name: '',
        age: '',
        gender: '男',
        major: '',
        class_id: ''
      },
      rules: {
        student_id: [{ required: true, message: '请输入学号', trigger: 'blur' }],
        name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
        age: [{ required: true, message: '请输入年龄', trigger: 'blur' }],
        gender: [{ required: true, message: '请选择性别', trigger: 'blur' }],
        major: [{ required: true, message: '请输入专业', trigger: 'blur' }],
        class_id: [{ required: true, message: '请选择班级', trigger: 'blur' }]
      }
    }
  },
  computed: {
    filteredStudents() {
      if (!this.searchQuery) {
        return this.students
      }
      return this.students.filter(student => {
        return student.name.includes(this.searchQuery) || student.student_id.includes(this.searchQuery)
      })
    }
  },
  mounted() {
    this.getStudents()
    this.getClasses()
  },
  methods: {
    async getStudents() {
      try {
        const response = await axios.get('http://localhost:5000/students')
        if (response.data.code === 200) {
          this.students = response.data.data
        }
      } catch (error) {
        console.error('获取学生列表失败:', error)
      }
    },
    async getClasses() {
      try {
        const response = await axios.get('http://localhost:5000/classes')
        if (response.data.code === 200) {
          this.classes = response.data.data
        }
      } catch (error) {
        console.error('获取班级列表失败:', error)
      }
    },
    handleEdit(row) {
      this.dialogTitle = '编辑学生'
      this.form = { ...row }
      this.dialogVisible = true
    },
    async handleDelete(id) {
      try {
        await this.$confirm('确定要删除这个学生吗？', '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        
        const response = await axios.delete(`http://localhost:5000/students/${id}`)
        if (response.data.code === 200) {
          await this.getStudents()
          this.$message({ type: 'success', message: '删除成功' })
        }
      } catch (error) {
        console.error('删除学生失败:', error)
      }
    },
    async handleSubmit() {
      this.$refs.formRef.validate(async (valid) => {
        if (valid) {
          try {
            if (this.form.id) {
              // 编辑
              const response = await axios.put(`http://localhost:5000/students/${this.form.id}`, this.form)
              if (response.data.code === 200) {
                await this.getStudents()
                this.$message({ type: 'success', message: '编辑成功' })
              }
            } else {
              // 新增
              const response = await axios.post('http://localhost:5000/students', this.form)
              if (response.data.code === 200) {
                await this.getStudents()
                this.$message({ type: 'success', message: '新增成功' })
              }
            }
            this.dialogVisible = false
            this.resetForm()
          } catch (error) {
            console.error('操作失败:', error)
          }
        }
      })
    },
    resetForm() {
      this.form = {
        id: '',
        student_id: '',
        name: '',
        age: '',
        gender: '男',
        major: '',
        class_id: ''
      }
    }
  }
}
</script>

<style scoped>
.student-container {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.student-header {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}

.dialog-footer {
  text-align: right;
}
</style>