import { defineStore } from 'pinia'
import api, { tokenStorage } from '@/services/api'
import { useTaskStore } from '@/stores/task'
export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null, // { id, username, email, first_name, last_name, full_name }
    accessToken: tokenStorage.getAccess(),
  }),
  getters: {
    isLoggedIn: (state) => !!state.accessToken,
    displayName: (state) => (state.user ? state.user.full_name : ''),
    // "Jordan" for the welcome message
    firstName: (state) => (state.user ? state.user.first_name || state.user.username : ''),
    // "JL" for the avatar circle
    initials: (state) => {
      const name = state.user ? state.user.full_name : ''
      return name
        .split(' ')
        .filter(Boolean)
        .slice(0, 2)
        .map((part) => part[0].toUpperCase())
        .join('')
    },
  },
  actions: {
    // Throws on failure. error.response.status === 401 means wrong username or password.
    async login({ username, password }) {
      const { data } = await api.post('auth/login/', { username, password }) // CHANGED
      tokenStorage.set(data.access, data.refresh)
      this.accessToken = data.access
      await this.fetchMe()
    },
    // Creates the account, then logs in. A 400 error carries field errors:
    // error.response.data = { username: ['...'], email: ['...'], password: ['...'], ... }
    async register({ username, email, password, password2 }) {
      await api.post('auth/register/', { username, email, password, password2 }) // CHANGED
      await this.login({ username, password })
    },
    async fetchMe() {
      const { data } = await api.get('auth/me/') // CHANGED
      this.user = data
    },
    logout() {
      tokenStorage.clear()
      this.accessToken = null
      this.user = null
      useTaskStore().$reset() // do not leave the previous user's tasks in memory
    },
  },
})