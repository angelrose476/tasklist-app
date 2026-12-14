import { defineStore } from 'pinia'
import api from '@/services/api'
export const useTaskStore = defineStore('task', {
  state: () => ({
    items: [], // the logged-in user's tasks
    loading: false, // true while fetchTasks() is running
    loaded: false, // true after the first successful fetch (used for the skeleton state)
    error: null, // text shown on the dashboard error state
    searchQuery: '', // typed in the navbar search box
    flashMessage: '', // one-time success banner shown on the dashboard
  }),
  getters: {
    total: (state) => state.items.length,
    completedCount: (state) => state.items.filter((task) => task.is_completed).length,
    pendingCount: (state) => state.items.filter((task) => !task.is_completed).length,
    // The list after applying the navbar search
    filteredItems: (state) => {
      const query = state.searchQuery.trim().toLowerCase()
      if (!query) return state.items
      return state.items.filter(
        (task) =>
          task.title.toLowerCase().includes(query) ||
          (task.description || '').toLowerCase().includes(query),
      )
    },
    getById: (state) => (id) => state.items.find((task) => task.id === Number(id)),
  },
  actions: {
    // Never throws. Success fills items. Failure sets error.
    async fetchTasks() {
      this.loading = true
      this.error = null
      try {
        const { data } = await api.get('tasks/')
        this.items = data
        this.loaded = true
      } catch {
        this.error = "We couldn't load your tasks. Check your connection, then try again."
      } finally {
        this.loading = false
      }
    },
    // Used by the edit page. Throws (404) if the task does not exist or is not yours.
    async fetchTask(id) {
      const existing = this.getById(id)
      if (existing) return existing
      const { data } = await api.get(`tasks/${Number(id)}/`)
      return data
    },
    // The next four throw on failure, so the page that called them can show the error.
    async createTask(payload) {
      const { data } = await api.post('tasks/', payload)
      this.items.unshift(data)
      return data
    },
    async updateTask(id, payload) {
      const taskId = Number(id)
       const { data } = await api.patch(`tasks/${taskId}/`, payload)
      const index = this.items.findIndex((task) => task.id === taskId)
      if (index !== -1) this.items[index] = data
      return data
    },
    toggleCompleted(task) {
      return this.updateTask(task.id, { is_completed: !task.is_completed })
    },
    async deleteTask(id) {
      const taskId = Number(id)
      await api.delete(`tasks/${taskId}/`)
      this.items = this.items.filter((task) => task.id !== taskId)
    },
    setFlash(message) {
      this.flashMessage = message
    },
    clearFlash() {
      this.flashMessage = ''
    },
  },
})