import axios from 'axios'
import router from '../router'

const instance = axios.create({
    baseURL: '/api/v1',
    headers: { 'x-server': 'django server' },
})

// instance.post = async (url, params, options) => {
//     return await instance.post(url, params, options)
// }
// instance.get = async (url, params, options) => {
//     return await instance.get(url, params, options)
// }

// instance.patch = async (url, params, options) => {
//     return await instance.patch(url, params, options)
// }

// 添加响应拦截器
instance.interceptors.response.use(
    (response) => {
        // 2xx 范围内的状态码都会触发该函数。
        // 对响应数据做点什么
        console.log('****** 响应拦截器-正常 ******')
        console.log(response)
        // {code: 10000, message: '未知错误'}
        console.log('****** 响应拦截器-正常 ******')
        if (response.data && response.data.code && response.data.code >= 40000) {
            localStorage.removeItem('token')
            router.push('/login')
        }
        return response.data
    },
    (error) => {
        // 超出 2xx , 4xx, 5xx
        // 对后端口响应错误做点什么
        console.log('****** 响应拦截器-错误 ******')
        console.log({
            message: error.message,
            code: error.code,
            status: error.response?.status,
            statusText: error.response?.statusText,
            data: error.response?.data,
            headers: error.response?.headers,
            config: error.config,
            request: error.request,
        })
        console.log('****** 响应拦截器-错误 ******')
        // return Promise.reject(error)
        // error = {"code":  error.code, "message": "error.message"}
        return error
    }
)

// 请求拦截器
instance.interceptors.request.use((config) => {
    // 拦截所有请求，获取token,带着token访问后端
    config.headers.Authorization = 'Bearer ' + localStorage.getItem('token')
    return config
})

instance.$post = async (url, data, options) => {
    // instance
    //     .post(url, data)
    //     .then((response) => {
    //         console.log(response, '@@@@@@')
    //     })
    //     .catch((reason) => {
    //         console.log(reason, '@@@@@@')
    //     })

    // const response = await instance.post(url, data)
    // console.log('*****', url, '*****')
    // return response
    // 等效
    console.log('*****', url, '*****')
    return await instance.post(url, data)
}

instance.$get = async (url, options) => {
    console.log('*****', url, '*****')
    return await instance.get(url, options)
}

instance.$patch = async (url, options) => {
    console.log('*****', url, '*****')
    return await instance.patch(url, options)
}

instance.$put = async (url, options) => {
    console.log('*****', url, '*****')
    return await instance.put(url, options)
}

instance.$delete = async (url, options) => {
    console.log('*****', url, '*****')
    return await instance.delete(url, options)
}
export default instance
