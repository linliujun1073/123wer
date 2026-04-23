<template>
  <div class="statistics-container">
    <div class="stats-card">
      <h3>学生统计</h3>
      <div class="stats-grid">
        <div class="stat-item">
          <div class="stat-number">{{ totalStudents }}</div>
          <div class="stat-label">总学生数</div>
        </div>
        <div class="stat-item">
          <div class="stat-number">{{ maleStudents }}</div>
          <div class="stat-label">男生数</div>
        </div>
        <div class="stat-item">
          <div class="stat-number">{{ femaleStudents }}</div>
          <div class="stat-label">女生数</div>
        </div>
        <div class="stat-item">
          <div class="stat-number">{{ avgAge.toFixed(1) }}</div>
          <div class="stat-label">平均年龄</div>
        </div>
      </div>
    </div>

    <div class="chart-card">
      <h3>专业分布</h3>
      <div class="chart-container">
        <el-empty v-if="majorDistribution.length === 0" description="暂无数据" />
        <div v-else class="pie-chart">
          <div v-for="(item, index) in majorDistribution" :key="index" class="pie-item">
            <div class="pie-color" :style="{ backgroundColor: colors[index % colors.length] }"></div>
            <div class="pie-info">
              <span class="pie-name">{{ item.major }}</span>
              <span class="pie-count">{{ item.count }}人</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      statistics: {
        total: 0,
        male: 0,
        female: 0,
        avg_age: 0,
        major_distribution: []
      },
      colors: ['#409eff', '#67c23a', '#e6a23c', '#f56c6c', '#909399']
    }
  },
  computed: {
    totalStudents() {
      return this.statistics.total
    },
    maleStudents() {
      return this.statistics.male
    },
    femaleStudents() {
      return this.statistics.female
    },
    avgAge() {
      return this.statistics.avg_age
    },
    majorDistribution() {
      return this.statistics.major_distribution
    }
  },
  mounted() {
    this.getStatistics()
  },
  methods: {
    async getStatistics() {
      try {
        const response = await axios.get('http://localhost:5000/statistics')
        if (response.data.code === 200) {
          this.statistics = response.data.data
        }
      } catch (error) {
        console.error('获取统计数据失败:', error)
      }
    }
  }
}
</script>

<style scoped>
.statistics-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stats-card,
.chart-card {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.stats-card h3,
.chart-card h3 {
  margin-bottom: 20px;
  color: #333;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.stat-item {
  background: #f5f7fa;
  padding: 20px;
  border-radius: 8px;
  text-align: center;
  transition: transform 0.3s ease;
}

.stat-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.stat-number {
  font-size: 24px;
  font-weight: bold;
  color: #409eff;
  margin-bottom: 10px;
}

.stat-label {
  font-size: 14px;
  color: #606266;
}

.chart-container {
  height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.pie-chart {
  width: 100%;
  max-width: 400px;
}

.pie-item {
  display: flex;
  align-items: center;
  margin-bottom: 15px;
}

.pie-color {
  width: 20px;
  height: 20px;
  border-radius: 4px;
  margin-right: 10px;
}

.pie-info {
  flex: 1;
  display: flex;
  justify-content: space-between;
}

.pie-name {
  font-size: 14px;
  color: #333;
}

.pie-count {
  font-size: 14px;
  color: #606266;
  font-weight: 500;
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>