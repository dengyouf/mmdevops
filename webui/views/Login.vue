<template>
    <div class="login-container">
        <div class="login-box">
            <div class="logo">
                <img src="../src/assets/logo.png" alt="logo" />
            </div>
            <div class="form-style">
                <el-form ref="loginFormDataRef" :rules="loginFormDataRules" :model="loginFormData">
                    <el-form-item prop="username">
                        <el-input type="text" placeholder="请输入用户名" v-model="loginFormData.username" prefix-icon="User" size="large"></el-input>
                    </el-form-item>
                    <el-form-item prop="password">
                        <el-input type="password" placeholder="请输入密码" v-model="loginFormData.password" show-password prefix-icon="Lock" size="large" @keyup.enter="loginBtn"></el-input>
                    </el-form-item>
                    <el-form-item class="btns">
                        <el-button type="primary" size="large" @click="loginBtn(loginFormDataRef)">登 陆</el-button>
                        <el-button size="large" @click="resetBtn(loginFormDataRef)">重 置</el-button>
                    </el-form-item>
                </el-form>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ElMessage, ElNotification } from 'element-plus'
import { reactive, ref } from 'vue'
import { getCurrentInstance } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const { proxy } = getCurrentInstance()

const loginFormData = reactive({
    username: 'admin',
    password: 'admin123',
})
const loginFormDataRules = reactive({
    username: [
        { required: true, message: '用户名不能为空', trigger: 'blur' },
        { min: 3, max: 12, message: '用户名长度应在3～12之间', trigger: 'blur' },
    ],
    password: [
        { required: true, message: '密码不能为空', trigger: 'blur' },
        { min: 6, max: 100, message: '密码长度应大于6位', trigger: 'blur' },
    ],
})

const loginFormDataRef = ref(null)
const loginBtn = async (formEl) => {
    console.log('****** loginBtn ******')
    if (!formEl) return
    try {
        await formEl.validate()
        console.log('调用登录接口...', loginFormData)
        // 调用登录接口...
        // proxy.$http
        //     .post('/post', loginFormData)
        //     .then((response) => {
        //         console.log(response, '######')
        //     })
        //     .catch((reason) => {
        //         console.log(reason, '@@@@@@')
        //     })
        const response = await proxy.$http.$post('/users/login/', loginFormData)
        // 登陆失败,
        // 接口约定： 失败返回的数据格式为： {"code": "xxx", "message": "xxx"}
        if (response.code) {
            ElNotification({
                title: 'Error',
                message: response.message,
                type: 'error',
                duration: 3000,
            })
        } else {
            // 登陆成功
            ElNotification({
                title: 'Success',
                message: '登陆成功，跳转到首页',
                type: 'success',
                duration: 3000,
            })
            // 保存token,并跳转至主页
            localStorage.setItem('token', response.access)
            router.push('/home')
        }
    } catch (error) {
        console.log('校验失败', error)
        ElMessage({
            message: '请正确填写用户名和密码',
            type: 'error',
            duration: 5000,
            showClose: true,
        })
    }
}

const resetBtn = (formEl) => {
    console.log('****** resetBtn ******')
    if (!formEl) return
    formEl.resetFields()
}
</script>

<style scoped>
/* 全局重置样式 - 清除所有元素的默认边距和盒模型 */
* {
    margin: 0; /* 清除外边距 */
    padding: 0; /* 清除内边距 */
    box-sizing: border-box; /* 设置盒模型为 border-box，宽度包含内边距和边框 */
}

/* ========== 登录容器 ========== */
.login-container {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); /* 紫蓝渐变背景，从左下到右上渐变 */
    height: 100vh; /* 占满整个视口高度 */
    display: flex; /* 使用 Flex 弹性布局 */
    align-items: center; /* 垂直居中子元素 */
    justify-content: center; /* 水平居中子元素 */
}

/* ========== 登录卡片盒子 ========== */
.login-box {
    width: 460px; /* 固定宽度 */
    background: #ffffff; /* 白色背景 */
    border-radius: 24px; /* 圆角 24px，使卡片更圆润 */
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1); /* 向下投影阴影，增加立体感 */
    position: relative; /* 相对定位，为内部绝对定位的 logo 提供参考 */
    padding: 0 40px 50px 40px; /* 内边距：上 0，右 40px，下 50px，左 40px */
}

/* ========== Logo 圆形区域 ========== */
.logo {
    width: 90px; /* 宽 90px */
    height: 90px; /* 高 90px */
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); /* 与背景相同的渐变色 */
    border-radius: 50%; /* 圆角 50%，形成正圆形 */
    display: flex; /* Flex 布局 */
    align-items: center; /* 垂直居中 */
    justify-content: center; /* 水平居中 */
    margin: 0 auto; /* 水平居中 */
    position: relative; /* 相对定位 */
    top: -45px; /* 向上偏移 45px，让 logo 一半在盒子外部 */
    margin-bottom: -20px; /* 负边距，抵消向上偏移占用的空间 */
    box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3); /* 带主题色的阴影 */
}

/* Logo 内部图片样式 */
.logo img {
    width: 55px; /* 图片宽 55px */
    height: 55px; /* 图片高 55px */
    object-fit: contain; /* 保持图片比例，完整显示在容器内 */
    filter: brightness(0) invert(1); /* 滤镜：亮度归零 + 反色，将彩色图片变为白色 */
}

/* ========== 表单项容器 ========== */
.form-style {
    margin-top: 20px; /* 上边距 20px，与 logo 保持距离 */
}

/* 每个表单项之间的间距 */
.form-style :deep(.el-form-item) {
    margin-bottom: 24px; /* 下边距 24px */
}

/* 输入框外层包裹容器样式 */
.form-style :deep(.el-input__wrapper) {
    border-radius: 12px; /* 圆角 12px */
    box-shadow: 0 0 0 1px #e0e0e0 inset; /* 内阴影模拟边框，比 border 更平滑 */
    transition: all 0.3s ease; /* 所有属性变化时执行 0.3 秒缓动过渡动画 */
}

/* 鼠标悬停时输入框边框变为主题色 */
.form-style :deep(.el-input__wrapper:hover) {
    box-shadow: 0 0 0 1px #667eea inset; /* 边框变为主题紫色 */
}

/* 输入框获得焦点时的样式（高亮效果） */
.form-style :deep(.el-input__wrapper.is-focus) {
    box-shadow:
        0 0 0 2px rgba(102, 126, 234, 0.2),
        /* 外发光：半透紫，20%透明度 */ 0 0 0 1px #667eea inset; /* 内边框：主题紫色 */
}

/* 输入框内部文本样式 */
.form-style :deep(.el-input__inner) {
    font-size: 15px; /* 文字大小 15px */
}

/* ========== 按钮容器 ========== */
.btns {
    display: flex; /* Flex 布局 */
    gap: 16px; /* 两个按钮之间的间距 16px */
    margin-top: 32px; /* 上边距 32px，与密码输入框保持距离 */
}

/* 按钮通用样式 */
.btns .el-button {
    flex: 1; /* 两个按钮平均分配宽度 */
    height: 48px; /* 按钮高度 48px */
    border-radius: 12px; /* 圆角 12px */
    font-size: 16px; /* 文字大小 16px */
    font-weight: 500; /* 字重 500（中等粗细） */
    transition: all 0.3s ease; /* 过渡动画 */
}

/* 登录按钮（主要按钮）样式 */
.btns .el-button--primary {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); /* 渐变背景 */
    border: none; /* 移除默认边框 */
}

/* 登录按钮悬停效果：上浮 + 阴影 */
.btns .el-button--primary:hover {
    transform: translateY(-2px); /* 向上平移 2px，产生上浮感 */
    box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4); /* 增强阴影 */
}

/* 重置按钮（默认按钮）样式 */
.btns .el-button--default {
    border: 1px solid #e0e0e0; /* 浅灰色边框 */
    color: #666; /* 深灰色文字 */
}

/* 重置按钮悬停效果：边框和文字变主题色 + 上浮 */
.btns .el-button--default:hover {
    border-color: #667eea; /* 边框变主题紫色 */
    color: #667eea; /* 文字变主题紫色 */
    transform: translateY(-2px); /* 向上平移 2px */
}

/* ========== 响应式适配（移动端） ========== */
@media (max-width: 520px) {
    /* 当屏幕宽度小于等于 520px 时 */
    /* 登录卡片宽度自适应，内边距减小 */
    .login-box {
        width: 90%; /* 宽度占屏幕 90% */
        padding: 0 20px 40px 20px; /* 左右内边距减小为 20px */
    }

    /* Logo 尺寸缩小 */
    .logo {
        width: 75px; /* 宽 75px */
        height: 75px; /* 高 75px */
        top: -37px; /* 向上偏移 37px（高度的一半） */
    }

    /* Logo 内部图片缩小 */
    .logo img {
        width: 45px; /* 宽 45px */
        height: 45px; /* 高 45px */
    }

    /* 按钮高度和文字大小调整 */
    .btns .el-button {
        height: 44px; /* 高度减为 44px */
        font-size: 15px; /* 文字大小减为 15px */
    }
}
</style>
