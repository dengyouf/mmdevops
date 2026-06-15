import { defineStore } from 'pinia'
import { computed, reactive } from 'vue'

// export const useUserStore = defineStore('user', {
//     state: () => ({ user: { id: 0, username: 'dengyouf' } }),
//     getters: {
//         getUserInfo: (state) => {
//             return state.user.username
//         },
//     },
//     actions: {
//         setUserInfo(user) {
//             this.user = user
//         },
//     },
// })

export const useUserStore = defineStore('user', () => {
    const userInfo = reactive({
        user: { id: 0, username: 'dengyouf' },
    })
    const getUserInfo = computed(() => {
        return userInfo.user.username
    })
    function setUserInfo(user) {
        return (userInfo.user = user)
    }

    return { userInfo, getUserInfo, setUserInfo }
})
