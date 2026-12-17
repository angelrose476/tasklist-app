<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import AppIcon from '@/components/layout/AppIcon.vue'
import TaskForm from '@/components/tasks/TaskForm.vue'
import { useTaskStore } from '@/stores/task'
const router = useRouter()
const tasks = useTaskStore()
const saving = ref(false)
const serverErrors = ref({})
const formError = ref('')
async function createTask(payload) {
  saving.value = true
  serverErrors.value = {}
  formError.value = ''
  try {
    const task = await tasks.createTask(payload)
    // The dashboard shows this message in a green banner.
    tasks.setFlash(`Task created successfully. ${task.title} is now on your list.`)
    router.push({ name: 'dashboard' })
  } catch (error) {
    serverErrors.value = error.response && error.response.data ? error.response.data : {}
    formError.value = "We couldn't save your task. Please try again."
  } finally {
    saving.value = false
  }
}
</script>
<template>
  <div class="task-page">
    <h1 class="page-title">Create a task</h1>
    <p class="page-subtitle">Add a few details to keep your day moving.</p>
    <section class="card form-card">
      <h2 class="card-title">New task details</h2>
      <p class="card-subtitle">A clear title and a short description help you stay on track.</p>
      <p v-if="formError" class="banner banner-danger" role="alert">
        <AppIcon name="alert" :size="14" />
        {{ formError }}
      </p>
      <TaskForm
        submit-label="Save task"
        :saving="saving"
        :server-errors="serverErrors"
        @submit="createTask"
        @cancel="router.push({ name: 'dashboard' })"
      />
    </section>
  </div>
</template>
<style scoped>
.task-page {
  max-width: 560px;
  margin: 0 auto;
}
.form-card {
  margin-top: 20px;
  padding: 24px;
}
.card-title {
  font-size: 16px;
}
.card-subtitle {
  margin: 2px 0 18px;
  color: var(--muted);
}
.banner {
  margin-bottom: 14px;
}
</style>
