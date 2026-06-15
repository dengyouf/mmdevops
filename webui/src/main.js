import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router/index.js'
// import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import axios from './utils/http.js'
import zhCn from 'element-plus/es/locale/lang/zh-cn'

import { createPinia } from 'pinia'

const pinia = createPinia()
const app = createApp(App)
app.config.globalProperties.$http = axios

app.use(pinia)

app.use(router)
// app.use(ElementPlus)
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
    app.component(key, component)
}

// app.use(ElementPlus, {
//   locale: zhCn,
// })
app.mount('#app')
