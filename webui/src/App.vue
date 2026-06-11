<script setup>
import LoginView from '../views/Login.vue'
import zhCn from 'element-plus/es/locale/lang/zh-cn'
</script>

<template>
    <el-config-provider :locale="zhCn">
        <RouterView />
    </el-config-provider>
</template>
