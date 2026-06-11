import { createWebHashHistory, createWebHistory, createRouter } from 'vue-router'

import LoginView from '../../views/Login.vue'
import HomeView from '../../views/Home.vue'
import DashView from '../../views/Dash.vue'
import UserView from '../../views/User.vue'

const routes = [
    { path: '/', component: HomeView },
    { path: '/login', component: LoginView },
    {
        path: '/home',
        component: HomeView,
        redirect: '/dashboard',
        children: [
            { path: '/dashboard', component: DashView },
            { path: '/users', component: UserView },
        ],
    },
]

const router = createRouter({
    // http://localhost:5173/#/login
    //   history: createWebHashHistory(),
    history: createWebHistory(),
    routes,
})

// 导航守卫,拦截器
// https://router.vuejs.org/zh/guide/advanced/navigation-guards
router.beforeEach((to, from) => {
    if (to.path !== '/login') {
        const tokenStr = localStorage.getItem('token')
        if (!tokenStr) {
            return '/login'
        }
    }
})

export default router
