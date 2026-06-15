<template>
    <div class="common-layout">
        <el-container>
            <el-aside :width="isCollapse ? '74px' : '220px'">
                <div class="sidenav">
                    <div class="brand">
                        <div class="logo">
                            <img src="../src/assets/logo.png" alt="" />
                        </div>
                        <div class="title" v-show="!isCollapse">运维平台</div>
                    </div>
                </div>
                <div class="menu">
                    <el-menu
                        active-text-color="#ffd04b"
                        background-color="transparent"
                        class="el-menu-vertical-demo"
                        :default-active="$route.path"
                        text-color="rgba(255, 255, 255, 0.85)"
                        :collapse="isCollapse"
                        unique-opened
                        :collapse-transition="false"
                        :router="true"
                    >
                        <el-menu-item index="/dashboard">
                            <el-icon>
                                <DataAnalysis />
                            </el-icon>
                            <span>仪表盘</span>
                        </el-menu-item>
                        <el-sub-menu :index="String(item.id)" v-for="item in menus.items" :key="item.id">
                            <template #title
                                ><el-icon><component :is="item.icon"></component></el-icon><span>{{ item.name }}</span></template
                            >
                            <el-menu-item :index="sub.path || ''" v-for="sub in item.children" :key="sub.id"
                                ><el-icon><component :is="sub.icon"></component></el-icon><span>{{ sub.name }}</span></el-menu-item
                            >
                        </el-sub-menu>
                    </el-menu>
                </div>
            </el-aside>

            <el-container>
                <el-header>
                    <!-- <Header :menu="isCollapse"></Header> -->
                    <!-- props -->
                    <!-- <Header ref="headerRef" :logout="logoutBtn" /> -->
                    <!-- 自定义事件 -->
                    <Header ref="headerRef" @logout="logoutBtn" />
                </el-header>
                <el-main>
                    <router-view />
                </el-main>
            </el-container>
        </el-container>
    </div>
</template>

<script setup>
import { getCurrentInstance, onMounted, ref, reactive, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import Header from '../src/components/Header.vue'

const headerRef = ref('header')
const isCollapse = computed(() => {
    return headerRef.value.isCollapse
})



const route = useRoute()
// const isCollapse = ref(false)
// setInterval(() => {
//     isCollapse.value = !isCollapse.value
// }, 3000)
// const toggleCollapse = () => {
//     isCollapse.value = !isCollapse.value
// }

const router = useRouter()
const logoutBtn = () => {
    localStorage.removeItem('token')
    router.push('/login')
}

const { proxy } = getCurrentInstance()
const menus = reactive({ items: [] })
const getMenulist = async () => {
    const response = await proxy.$http.$get('/menus/')
    // if (response.code) {
    //     proxy.$message({
    //         message: '登陆信息已失效，即将跳转到登录页',
    //         type: 'warning',
    //     })
    //     router.push('/login')
    // } else {
    //     menus.items = response
    // }
    // 上面放到响应拦截器实现
    menus.items = response
}

onMounted(() => {
    getMenulist()
})
</script>

<style scoped>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

.common-layout {
    height: 100vh;
    overflow: hidden;
}

/* 侧边栏整体背景 */
.el-aside {
    height: 100vh;
    background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    overflow-x: hidden;
    transition: width 0.3s ease;
    box-shadow: 2px 0 12px rgba(0, 0, 0, 0.1);
}

/* 导航栏容器 */
.sidenav {
    padding: 20px 16px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 16px;
}

/* brand 品牌区域 */
.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 8px 12px;
    background: rgba(255, 255, 255, 0.12);
    border-radius: 12px;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
    cursor: pointer;
}

.brand:hover {
    background: rgba(255, 255, 255, 0.2);
    transform: translateY(-2px);
}

/* logo 图片 */
.logo {
    flex-shrink: 0;
    display: flex;
    align-items: center;
}

.logo img {
    height: 36px;
    width: 36px;
    border-radius: 10px;
    object-fit: cover;
}

/* 标题文字 */
.title {
    font-size: 18px;
    font-weight: 600;
    color: #ffffff;
    letter-spacing: 1px;
    white-space: nowrap;
    background: linear-gradient(135deg, #fff 0%, #e0d4ff 100%);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    text-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

/* 菜单容器 */
.menu {
    padding: 0 12px;
}

/* 菜单样式覆盖 */
:deep(.el-menu) {
    border-right: none;
    background: transparent !important;
}

:deep(.el-menu-item) {
    border-radius: 10px;
    margin-bottom: 4px;
    height: 44px;
    line-height: 44px;
    transition: all 0.3s ease;
}

:deep(.el-menu-item:hover) {
    background: rgba(255, 255, 255, 0.15) !important;
    transform: translateX(4px);
}

:deep(.el-menu-item.is-active) {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.25) 0%, rgba(255, 255, 255, 0.15) 100%) !important;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

:deep(.el-sub-menu .el-sub-menu__title) {
    border-radius: 10px;
    margin-bottom: 4px;
    height: 44px;
    line-height: 44px;
    transition: all 0.3s ease;
}

:deep(.el-sub-menu .el-sub-menu__title:hover) {
    background: rgba(255, 255, 255, 0.15) !important;
}

:deep(.el-sub-menu.is-opened .el-sub-menu__title) {
    background: rgba(255, 255, 255, 0.1) !important;
}

/* 子菜单样式 */
:deep(.el-menu--inline .el-menu-item) {
    padding-left: 52px !important;
    background: rgba(255, 255, 255, 0.05) !important;
    margin: 2px 8px;
}

:deep(.el-menu--inline .el-menu-item:hover) {
    background: rgba(255, 255, 255, 0.12) !important;
}

/* Main 区域 */
.el-main {
    background: #f0ebff;
    padding: 20px;
    overflow-y: auto;
    color: #2d1b4e;
}

/* 滚动条美化 */
.el-main::-webkit-scrollbar {
    width: 6px;
}

.el-main::-webkit-scrollbar-track {
    background: #e0d4ff;
    border-radius: 3px;
}

.el-main::-webkit-scrollbar-thumb {
    background: #7c5cbf;
    border-radius: 3px;
}

.el-main::-webkit-scrollbar-thumb:hover {
    background: #667eea;
}

/* 折叠状态下的菜单 */
:deep(.el-menu--collapse) {
    width: 64px;
}

:deep(.el-menu--collapse .el-menu-item) {
    justify-content: center;
    padding: 0 !important;
}

:deep(.el-menu--collapse .el-sub-menu .el-sub-menu__title) {
    justify-content: center;
    padding: 0 !important;
}

:deep(.el-menu--collapse .el-menu-item span) {
    display: none;
}

:deep(.el-menu--collapse .el-sub-menu__title span) {
    display: none;
}
</style>
