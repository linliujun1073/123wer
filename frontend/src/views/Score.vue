<template>
  <div class="score-container">
    <div class="score-header">
      <el-button type="primary" @click="dialogVisible = true">新增成绩</el-button>
      <el-input
        v-model="searchQuery"
        placeholder="搜索学生姓名"
        style="width: 300px; margin-left: 20px"
        prefix-icon="el-icon-search"
      />
    </div>
    <el-table :data="filteredScores" style="width: 100%">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="student_id" label="学号" />
      <el-table-column prop="student_name" label="学生姓名" />
      <el-table-column prop="course" label="课程" />
      <el-table-column prop="score" label="成绩" width="100" />
      <el-table-column prop="semester" label="学期" />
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
        <el-form-item label="学生" prop="student_id">
          <el-select v-model="form.student_id" placeholder="请选择学生">
            <el-option
              v-for="student in students"
              :key="student.id"
              :label="`${student.student_id} - ${student.name}`"
              :value="student.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="课程" prop="course">
          <el-input v-model="form.course" placeholder="请输入课程名称"></el-input>
        </el-form-item>
        <el-form-item label="成绩" prop="score">
          <el-input type="number" v-model="form.score" placeholder="请输入成绩"></el-input>
        </el-form-item>
        <el-form-item label="学期" prop="semester">
          <el-input v-model="form.semester" placeholder="请输入学期，如：2024-2025第一学期"></el-input>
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
      scores: [],
      students: [],
      searchQuery: '',
      dialogVisible: false,
      dialogTitle: '新增成绩',
      form: {
        id: '',
        student_id: '',
        course: '',
        score: '',
        semester: ''
      },
      rules: {
        student_id: [{ required: true, message: '请选择学生', trigger: 'blur' }],
        course: [{ required: true, message: '请输入课程名称', trigger: 'blur' }],
        score: [{ required: true, message: '请输入成绩', trigger: 'blur' }],
        semester: [{ required: true, message: '请输入学期', trigger: 'blur' }]
      }
    }
  },
  computed: {
    filteredScores() {
      if (!this.searchQuery) {
        return this.scores
      }
      return this.scores.filter(score => {
        return score.student_name.includes(this.searchQuery)
      })
    }
  },
  mounted() {
    this.getScores()
    this.getStudents()
  },
  methods: {
    async getScores() {
      try {
        const response = await axios.get('http://localhost:5000/scores')
        if (response.data.code === 200) {
          this.scores = response.data.data
        }
      } catch (error) {
        console.error('获取成绩列表失败:', error)
      }
    },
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
    handleEdit(row) {
      this.dialogTitle = '编辑成绩'
      this.form = { ...row }
      this.dialogVisible = true
    },
    async handleDelete(id) {
      try {
        await this.$confirm('确定要删除这个成绩吗？', '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        
        const response = await axios.delete(`http://localhost:5000/scores/${id}`)
        if (response.data.code === 200) {
          await this.getScores()
          this.$message({ type: 'success', message: '删除成功' })
        }
      } catch (error) {
        console.error('删除成绩失败:', error)
      }
    },
    async handleSubmit() {
      this.$refs.formRef.validate(async (valid) => {
        if (valid) {
          try {
            if (this.form.id) {
              // 编辑
              const response = await axios.put(`http://localhost:5000/scores/${this.form.id}`, this.form)
              if (response.data.code === 200) {
                await this.getScores()
                this.$message({ type: 'success', message: '编辑成功' })
              }
            } else {
              // 新增
              const response = await axios.post('http://localhost:5000/scores', this.form)
              if (response.data.code === 200) {
                await this.getScores()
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
        course: '',
        score: '',
        semester: ''
      }
    }
  }
}
</script>

<style scoped>
.score-container {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.score-header {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}

.dialog-footer {
  text-align: right;
}
</style>