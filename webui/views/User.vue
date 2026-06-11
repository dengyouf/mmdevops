<template>
    <div class="main-layout">
        <el-row>
            <el-col>
                <el-card>
                    <el-breadcrumb separator="/">
                        <el-breadcrumb-item :to="{ path: '/home' }">首页</el-breadcrumb-item>
                        <el-breadcrumb-item>
                            <a href="/users">用户管理</a>
                        </el-breadcrumb-item>
                        <el-breadcrumb-item>用户列表</el-breadcrumb-item>
                    </el-breadcrumb>
                </el-card>
            </el-col>
        </el-row>
        <div class="main-content">
            <el-card>
                <div class="search">
                    <el-row>
                        <el-col :span="10">
                            <el-input v-model="searchData" style="width: 240px" placeholder="请输入查询字符串">
                                <template #append> <el-button :icon="Search" @click="searchBtn" /> </template
                            ></el-input>
                        </el-col>
                        <el-col :span="14">
                            <el-button type="info" @click="dialogFormVisible = true">新增用户</el-button>
                        </el-col>
                    </el-row>
                </div>
                <el-row>
                    <el-table :data="userList.list" style="width: 100%" border empty-text="暂无数据">
                        <el-table-column type="index" width="80" label="序号" />
                        <el-table-column prop="username" label="用户名" />
                        <el-table-column prop="is_superuser" label="管理员" #default="{ row }">
                            <el-switch :disabled="row.id === 1 ? true : false" v-model="row.is_superuser" @change="handleChangeSuperUser(row)" />
                        </el-table-column>
                        <el-table-column prop="is_active" label="是否激活" #default="{ row }">
                            <!-- <template #default="scope"> -->
                            <!-- <el-switch v-model="scope.row.is_active" /> -->
                            <el-switch :disabled="row.id === 1 ? true : false" v-model="row.is_active" inline-prompt :active-icon="Check" :inactive-icon="Close" @change="handleActiveChange(row)" />
                            <!-- </template>  -->
                        </el-table-column>
                        <el-table-column prop="email" label="邮箱" width="180" />
                        <el-table-column prop="phone" label="电话" />
                        <el-table-column label="操作" #default="{ row }">
                            <el-button :icon="Edit" type="primary" size="small" @click="handleEdit(row)"></el-button>
                            <el-button v-if="row.id != 1" :icon="Delete" type="danger" size="small" @click="handleDel(row)"></el-button>
                        </el-table-column>
                    </el-table>
                </el-row>
            </el-card>
            <el-row v-if="userList.pagination.count != 0">
                <!-- 修正分页组件：移除事件，只使用 v-model -->
                <el-pagination
                    v-model:current-page="userList.pagination.page"
                    :page-sizes="[2, 4, 6, 8]"
                    v-model:page-size="userList.pagination.size"
                    layout="total, sizes, prev, pager, next, jumper"
                    :total="userList.pagination.total"
                    @size-change="handleSizeChange"
                    @current-change="handleCurrentChange"
                />
            </el-row>
        </div>
    </div>
    <!-- // 新增对话框对话框内容保持不变 -->
    <el-dialog v-model="dialogFormVisible" title="新增用户" width="500" @close="resetForm(addUserFormRef)">
        <el-form label-width="80px" style="max-width: 600px" :model="addUserForm" :rules="addRules" ref="addUserFormRef">
            <el-form-item label="用户名" prop="username">
                <el-input type="text" v-model="addUserForm.username" placeholder="请输入用户名" />
            </el-form-item>
            <el-form-item label="密 码" prop="password">
                <el-input type="password" v-model="addUserForm.password" placeholder="请输入用户密码" />
            </el-form-item>
            <el-form-item label="确认密码" prop="checkpass">
                <el-input type="password" v-model="addUserForm.checkpass" placeholder="请确认用户密码" />
            </el-form-item>
            <el-form-item label="邮箱" prop="email">
                <el-input type="text" v-model="addUserForm.email" placeholder="请输入用户邮箱" />
            </el-form-item>
            <el-form-item label="电话" prop="phone">
                <el-input type="text" v-model="addUserForm.phone" placeholder="请输入用户电话" />
            </el-form-item>
        </el-form>
        <template #footer>
            <div class="dialog-footer">
                <el-button @click="resetForm(addUserFormRef)">重置</el-button>
                <el-button type="primary" @click="addBtn(addUserFormRef)"> 提交 </el-button>
            </div>
        </template>
    </el-dialog>
    <!-- ... -->
    <!-- // 修改对话框对话框内容保持不变 -->
    <el-dialog v-model="dialogEditFormVisible" title="修改用户" width="500" @close="resetForm(editUserFormRef)">
        <el-form label-width="80px" style="max-width: 600px" :model="editUserForm" :rules="editRules" ref="editUserFormRef">
            <el-form-item label="用户名" prop="username">
                <el-input type="text" v-model="editUserForm.username" placeholder="请输入用户名" disabled />
            </el-form-item>
            <el-form-item label="邮箱" prop="email">
                <el-input type="text" v-model="editUserForm.email" placeholder="请输入用户邮箱" />
            </el-form-item>
            <el-form-item label="电话" prop="phone">
                <el-input type="text" v-model="editUserForm.phone" placeholder="请输入用户电话" />
            </el-form-item>
        </el-form>
        <template #footer>
            <div class="dialog-footer">
                <el-button @click="resetForm(editUserFormRef)">重置</el-button>
                <el-button type="primary" @click="editBtn(editUserFormRef)"> 提交 </el-button>
            </div>
        </template>
    </el-dialog>
    <!-- ... -->
</template>

<script setup>
import { Delete, Edit, Search, Check, Close } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { ref, reactive, watch, onMounted } from 'vue'
import { getCurrentInstance } from 'vue'

const searchData = ref('')

//
const dialogFormVisible = ref(false)
const addUserForm = reactive({
    username: '',
    password: '',
    checkpass: '',
    email: '92devops@sina.com',
    phone: '',
})

const addUserFormRef = ref({
    username: '',
    password: '',
    checkpass: '',
    email: '',
    phone: '',
})

const { proxy } = getCurrentInstance()

// 验证函数保持不变
const validatePass2 = (rule, value, callback) => {
    if (value === '') {
        callback(new Error('请再次输入密码'))
    } else if (value !== addUserForm.password) {
        callback(new Error('二次密码不匹配.'))
    } else {
        callback()
    }
}

const validateEmail = (rule, value, callback) => {
    let reg = /^[a-zA-Z0-9_%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/
    let arr = reg.exec(value)

    if (!arr) {
        callback(new Error('请输入合法的邮箱地址.'))
    } else {
        callback()
    }
}

const validatePhone = (rule, value, callback) => {
    if (value) {
        let reg = /^\d{11}$/
        let arr = reg.exec(value)

        if (!arr) {
            callback(new Error('请输入合法的手机号.'))
        } else {
            callback()
        }
    } else {
        callback()
    }
}

const addRules = reactive({
    username: [
        { required: true, message: '请输入用户名', trigger: 'blur' },
        { min: 3, max: 15, message: '用户名长度应为3-15位', trigger: 'blur' },
    ],
    password: [
        { required: true, message: '请输入密码', trigger: 'blur' },
        { min: 3, max: 32, message: '密码长度应为3-32位', trigger: 'blur' },
    ],
    checkpass: [{ validator: validatePass2, trigger: 'blur' }],
    email: [{ required: true, validator: validateEmail, trigger: 'blur' }],
    phone: [{ validator: validatePhone, trigger: 'blur' }],
})

const resetForm = (formEl) => {
    if (!formEl) return
    formEl.resetFields()
}

const closeDialog = () => {
    resetForm()
}

// // 监听分页变化，自动重新加载数据
// watch(
//     [currentPage, pageSize],
//     () => {
//         getUserList()
//     },
//     { immediate: true }
// ) // immediate: true 让组件加载时自动执行一次

const userList = reactive({
    list: [],
    pagination: { total: 0, size: 2, page: 1 },
})

const currentSize = ref(2)
const getUserList = async (page = 1, size = currentSize.value) => {
    if (!page) {
        page = 1
    }
    const response = await proxy.$http.$get('/users/', { params: { page, size, search: searchData.value } })
    userList.list = response.results
    userList.pagination = response.pagination
}
getUserList()

const addBtn = (formEl) => {
    if (!formEl) {
        console.log('获取不到表单实例')
        return
    }
    formEl.validate(async (valid, fields) => {
        if (valid) {
            console.log('数据校验成功，则开始向后端发送请求...')
            const response = await proxy.$http.$post('/users/', addUserForm)
            console.log(response)
            if (response.code) {
                ElMessage.error(response.message)
                dialogFormVisible.value = true
            } else {
                ElMessage.success(`${response.username}添加成功`)
                dialogFormVisible.value = false
                // 添加成功后刷新列表
                // getUserList()
            }
        } else {
            console.log('数据校验失败', fields)
            ElMessage.error('请正确填写表单')
        }
    })
}

// 分页
const handleSizeChange = (val) => {
    console.log(`${val} items per page`)
    currentSize.value = val
    getUserList(1, val)
}
const handleCurrentChange = (val) => {
    console.log(`current page: ${val}`)
    getUserList(val, currentSize.value)
}

// 激活
const handleActiveChange = (row) => {
    console.log(row)
    proxy.$http.$patch(`/users/${row.id}/`, { is_active: row.is_active })
}

// 管理员设置
const handleChangeSuperUser = (row) => {
    console.log(row)
    proxy.$http.$patch(`/users/${row.id}/`, { is_superuser: row.is_superuser })
}

// 查询
const searchBtn = async () => {
    try {
        await getUserList()
    } catch (error) {
        console.error('搜索用户列表失败:', error)
        proxy.$message.error('搜索用户列表失败')
    }
}

// 修改用户
const dialogEditFormVisible = ref(false)
const editUserForm = reactive({
    username: '',
    email: '92devops@sina.com',
    phone: '',
})

const editUserFormRef = ref({
    username: '',
    email: '',
    phone: '',
})

const editRules = reactive({
    // username: [
    //     { required: true, message: '请输入用户名', trigger: 'blur' },
    //     { min: 3, max: 15, message: '用户名长度应为3-15位', trigger: 'blur' },
    // ],
    email: [{ required: true, validator: validateEmail, trigger: 'blur' }],
    phone: [{ validator: validatePhone, trigger: 'blur' }],
})

const handleEdit = async (row) => {
    console.log(row)

    editUserForm.id = row.id
    editUserForm.username = row.username
    editUserForm.email = row.email
    editUserForm.phone = row.phone
    dialogEditFormVisible.value = true
}
const editBtn = (formEl) => {
    if (!formEl) {
        console.log('获取不到表单实例')
        return
    }
    formEl.validate(async (valid, fields) => {
        if (valid) {
            console.log('数据校验成功，则开始向后端发送请求...')
            const response = await proxy.$http.$patch(`/users/${editUserForm.id}/`, editUserForm)
            console.log(response)
            if (response.code) {
                ElMessage.error(response.message)
                dialogFormVisible.value = true
            } else {
                ElMessage.success(`${response.username}修改成功`)
                dialogEditFormVisible.value = false
                // 添加成功后刷新列表 方式1
                getUserList(userList.pagination.page)
            }
        } else {
            console.log('数据校验失败', fields)
            ElMessage.error('请正确填写表单')
        }
    })
}

// 删除用户
const handleDel = async (row) => {
    console.log(row)
    ElMessageBox.confirm(`确认删除用户${row.username}`, 'Warning', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'error',
    })

        .then(async () => {
            const response = await proxy.$http.$delete(`/users/${row.id}/`)
            if (response.code && response.code > 0) {
                ElMessage({
                    message: response.message,
                    type: 'error',
                    duration: 5000,
                })
            } else {
                ElMessage.success(`删除用户 ${row.username} 成功`)
                getUserList(userList.pagination.page)
            }
        })
        .catch(() => {
            ElMessage({
                type: 'info',
                message: 'Delete canceled',
            })
        })
}
</script>

<style lang="less" scoped>
.search {
    padding-bottom: 10px;
}
</style>
