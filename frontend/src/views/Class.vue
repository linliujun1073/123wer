<template>
  <div class="class-container">
    <div class="class-header">
      <el-button type="primary" @click="dialogVisible = true">新增班级</el-button>
      <el-input
        v-model="searchQuery"
        placeholder="搜索班级名称"
        style="width: 300px; margin-left: 20px"
        prefix-icon="el-icon-search"
      />
    </div>
    <el-table :data="filteredClasses" style="width: 100%">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="class_name" label="班级名称" />
      <el-table-column prop="major" label="专业" />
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
        <el-form-item label="班级名称" prop="class_name">
          <el-input v-model="form.class_name" placeholder="请输入班级名称"></el-input>
        </el-form-item>
        <el-form-item label="专业" prop="major">
          <el-input v-model="form.major" placeholder="请输入专业"></el-input>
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
      classes: [],
      searchQuery: '',
      dialogVisible: false,
      dialogTitle: '新增班级',
      form: {
        id: '',
        class_name: '',
        major: ''
      },
      rules: {
        class_name: [{ required: true, message: '请输入班级名称', trigger: 'blur' }],
        major: [{ required: true, message: '请输入专业', trigger: 'blur' }]
      }
    }
  },
  computed: {
    filteredClasses() {
      if (!this.searchQuery) {
        return this.classes
      }
      return this.classes.filter(cls => {
        return cls.class_name.includes(this.searchQuery)
      })
    }
  },
  mounted() {
    this.getClasses()
  },
  methods: {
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
      this.dialogTitle = '编辑班级'
      this.form = { ...row }
      this.dialogVisible = true
    },
    async handleDelete(id) {
      try {
        await this.$confirm('确定要删除这个班级吗？', '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        
        const response = await axios.delete(`http://localhost:5000/classes/${id}`)
        if (response.data.code === 200) {
          await this.getClasses()
          this.$message({ type: 'success', message: '删除成功' })
        }
      } catch (error) {
        console.error('删除班级失败:', error)
      }
    },
    async handleSubmit() {
      this.$refs.formRef.validate(async (valid) => {
        if (valid) {
          try {
            if (this.form.id) {
              // 编辑
              const response = await axios.put(`http://localhost:5000/classes/${this.form.id}`, this.form)
              if (response.data.code === 200) {
                await this.getClasses()
                this.$message({ type: 'success', message: '编辑成功' })
              }
            } else {
              // 新增
              const response = await axios.post('http://localhost:5000/classes', this.form)
              if (response.data.code === 200) {
                await this.getClasses()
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
        class_name: '',
        major: ''
      }
    }
  }
}
</script>

<style scoped>
.class-container {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.class-header {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}

.dialog-footer {
  text-align: right;
}
</style>