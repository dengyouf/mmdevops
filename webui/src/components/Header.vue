<template>
    <div class="custom-header">
        <el-header>
            <div class="header-left">
                <el-icon v-show="isCollapse" class="toggle-menu" @click="isCollapse = !isCollapse">
                    <Expand />
                </el-icon>
                <el-icon v-show="!isCollapse" class="toggle-menu" @click="isCollapse = !isCollapse">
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
                <el-dropdown @command="handleCommand">
                    <div class="user-info">
                        <el-avatar :size="32" src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png" />
                        <!-- <span class="username">{{ userinfo.user.username }}</span> -->
                        <span class="username">{{ userStore.getUserInfo }}</span>
                        <el-icon>
                            <ArrowDown />
                        </el-icon>
                    </div>
                    <template #dropdown>
                        <el-dropdown-menu>
                            <!-- <el-dropdown-item>个人中心</el-dropdown-item> -->
                            <el-dropdown-item command="chpwd">修改密码</el-dropdown-item>
                            <el-dropdown-item divided command="logout">退出登录</el-dropdown-item>
                        </el-dropdown-menu>
                    </template>
                </el-dropdown>
            </div>
        </el-header>
    </div>
</template>

<script setup>
import { Fold } from '@element-plus/icons-vue'
import { computed, getCurrentInstance, onMounted, reactive, ref } from 'vue'

const isCollapse = ref(false)
defineExpose({ isCollapse })

// const props = defineProps(['menu'])
// const isCollapse = computed(() => {
//     return props.menu
// })

// const logoutBtn = () => {
//     localStorage.removeItem('token')
//     router.push('/login')
// }

// props 实现父传子
// const props = defineProps(['logout'])

//  <!-- 自定义事件 -->
const emits = defineEmits(['logout'])

const handleCommand = (cmd) => {
    switch (cmd) {
        case 'chpwd':
            console.log('chpwd')
            break
        case 'logout':
            // console.log(props)
            // props.logout()
            emits('logout')
            break
        default:
            break
    }
}

const userinfo = reactive({ user: { id: 0, username: '' } })
import { useUserStore } from '../stores/user'
const userStore = useUserStore()
const { proxy } = getCurrentInstance()
const getUserInfo = async () => {
    const response = await proxy.$http.$get(`/users/whoami/`)
    // console.log(response)
    userinfo.user = response
    userStore.setUserInfo(userinfo.user)
}

getUserInfo()
// onMounted(()=>{
//     getUserInfo()
// })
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
    color: #ffffff;
}
</style>
