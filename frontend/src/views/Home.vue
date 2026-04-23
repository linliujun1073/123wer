<template>
  <div class="home-container">
    <div class="sidebar">
      <div class="logo">
        <h2>学生信息管理</h2>
      </div>
      <el-menu
        :default-active="activeMenu"
        class="el-menu-vertical-demo"
        router
        @select="handleSelect"
      >
        <el-menu-item index="/home/student">
          <el-icon><User /></el-icon>
          <span>学生管理</span>
        </el-menu-item>
        <el-menu-item index="/home/class">
          <el-icon><School /></el-icon>
          <span>班级管理</span>
        </el-menu-item>
        <el-menu-item index="/home/score">
          <el-icon><Document /></el-icon>
          <span>成绩管理</span>
        </el-menu-item>
        <el-menu-item index="/home/statistics">
          <el-icon><DataAnalysis /></el-icon>
          <span>信息统计</span>
        </el-menu-item>
      </el-menu>
      <div class="logout">
        <el-button type="danger" @click="handleLogout">退出登录</el-button>
      </div>
    </div>
    <div class="main-content">
      <div class="header">
        <h3>{{ currentTitle }}</h3>
      </div>
      <div class="content">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script>
import { User, School, Document, DataAnalysis } from '@element-plus/icons-vue'

export default {
  components: {
    User,
    School,
    Document,
    DataAnalysis
  },
  data() {
    return {
      activeMenu: '/home/student',
      currentTitle: '学生管理'
    }
  },
  methods: {
    handleSelect(key) {
      this.activeMenu = key
      if (key === '/home/student') {
        this.currentTitle = '学生管理'
      } else if (key === '/home/class') {
        this.currentTitle = '班级管理'
      } else if (key === '/home/score') {
        this.currentTitle = '成绩管理'
      } else if (key === '/home/statistics') {
        this.currentTitle = '信息统计'
      }
    },
    handleLogout() {
      localStorage.removeItem('token')
      this.$router.push('/login')
    }
  }
}
</script>

<style scoped>
.home-container {
  display: flex;
  min-height: 100vh;
}

.sidebar {
  width: 200px;
  background: #304156;
  color: white;
  display: flex;
  flex-direction: column;
}

.logo {
  padding: 20px;
  text-align: center;
  border-bottom: 1px solid #405467;
}

.logo h2 {
  font-size: 18px;
  margin: 0;
}

.el-menu-vertical-demo {
  flex: 1;
  background: #304156;
  border-right: none;
}

.el-menu-item {
  color: white;
  margin: 0 20px;
  height: 50px;
  line-height: 50px;
  border-radius: 4px;
}

.el-menu-item.is-active {
  background: #409eff;
  color: white;
}

.logout {
  padding: 20px;
  border-top: 1px solid #405467;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.header {
  padding: 0 20px;
  height: 60px;
  line-height: 60px;
  background: white;
  border-bottom: 1px solid #eaeaea;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.header h3 {
  margin: 0;
  font-size: 18px;
  color: #333;
}

.content {
  flex: 1;
  padding: 20px;
  overflow-y: auto;
}
</style>