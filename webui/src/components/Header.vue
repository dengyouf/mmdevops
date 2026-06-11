<template>
    <div class="custom-header">
        <el-header>
            <div class="header-left">
                <el-icon v-if="!isCollapse" class="toggle-menu" @click="toggleCollapse">
                    <Expand />
                </el-icon>
                <el-icon v-if="isCollapse" class="toggle-menu" @click="toggleCollapse">
                    <Fold />
                </el-icon>
                <span class="breadcrumb">首页 / 考勤管理</span>
            </div>
            <div class="header-right">
                <el-badge :value="3" class="badge-item">
                    <el-icon class="notice-icon">
                        <Bell />
                    </el-icon>
                </el-badge>
                <el-dropdown>
                    <div class="user-info">
                        <el-avatar :size="32" src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png" />
                        <span class="username">管理员</span>
                        <el-icon>
                            <ArrowDown />
                        </el-icon>
                    </div>
                    <template #dropdown>
                        <el-dropdown-menu>
                            <el-dropdown-item>个人中心</el-dropdown-item>
                            <el-dropdown-item>修改密码</el-dropdown-item>
                            <el-dropdown-item divided @click="logoutBtn">退出登录</el-dropdown-item>
                        </el-dropdown-menu>
                    </template>
                </el-dropdown>
            </div>
        </el-header>
    </div>
</template>

<script setup>
import { Fold } from '@element-plus/icons-vue'

const isCollapse = ref(false)
const toggleCollapse = () => {
    console.log('*****isCollapse*****', isCollapse.value)
    isCollapse.value = !isCollapse.value
}

const logoutBtn = () => {
    localStorage.removeItem('token')
    router.push('/login')
}
</script>

<style scoped>
.custom-header {
    /* height: 100vh; */
    overflow: hidden;
}
/* Header 样式 */
.el-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    background-attachment: fixed;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 24px;
    color: #ffffff;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.header-left {
    display: flex;
    align-items: center;
    gap: 20px;
}

.toggle-menu {
    font-size: 20px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.toggle-menu:hover {
    transform: scale(1.1);
    opacity: 0.8;
}

.breadcrumb {
    font-size: 14px;
    opacity: 0.9;
}

.header-right {
    display: flex;
    align-items: center;
    gap: 24px;
}

.badge-item {
    cursor: pointer;
}

.notice-icon {
    font-size: 20px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.notice-icon:hover {
    transform: scale(1.1);
    opacity: 0.8;
}

.user-info {
    display: flex;
    align-items: center;
    gap: 8px;
    cursor: pointer;
    padding: 4px 12px;
    border-radius: 20px;
    transition: all 0.3s ease;
}

.user-info:hover {
    background: rgba(255, 255, 255, 0.15);
}

.username {
    font-size: 14px;
    font-weight: 500;
}
</style>
