<script setup>
import { onMounted, ref } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import AppIcon from '@/components/layout/AppIcon.vue'
import ConfirmDialog from '@/components/tasks/ConfirmDialog.vue'
import TaskForm from '@/components/tasks/TaskForm.vue'
import { useTaskStore } from '@/stores/task'
const route = useRoute()
const router = useRouter()
const tasks = useTaskStore()
const task = ref(null)
const loading = ref(true)
const notFound = ref(false)
const saving = ref(false)
const deleting = ref(false)
const confirmOpen = ref(false)
const serverErrors = ref({})
const formError = ref('')
onMounted(async () => {
  try {
    task.value = await tasks.fetchTask(route.params.id)
  } catch {
    notFound.value = true // 404: the task does not exist or belongs to another user
  } finally {
    loading.value = false
  }
})
async function saveChanges(payload) {
  saving.value = true
  serverErrors.value = {}
  formError.value = ''
  try {
    await tasks.updateTask(task.value.id, payload)
    tasks.setFlash('Task updated successfully.')
    router.push({ name: 'dashboard' })
  } catch (error) {
    serverErrors.value = error.response && error.response.data ? error.response.data : {}
    formError.value = "We couldn't save your changes. Please try again."
  } finally {
    saving.value = false
  }
}
async function deleteTask() {
  deleting.value = true
  try {
    await tasks.deleteTask(task.value.id)
    tasks.setFlash('Task deleted.')
    router.push({ name: 'dashboard' })
  } catch {
    formError.value = "We couldn't delete this task. Please try again."
    confirmOpen.value = false
  } finally {
    deleting.value = false
  }
}
</script>
<template>
  <div class="task-page">
    <h1 class="page-title">Edit task</h1>
    <p class="page-subtitle">Update the task details below.</p>
    <section class="card form-card">
      <p v-if="loading" class="muted">Loading task...</p>
      <p v-else-if="notFound" class="muted">
        We couldn't find that task.
        <RouterLink :to="{ name: 'dashboard' }" class="link">Back to dashboard</RouterLink>
      </p>
      <template v-else>
        <h2 class="card-title">Task details</h2>
        <p class="card-subtitle">Make the changes you need and save when you're ready.</p>
        <p v-if="formError" class="banner banner-danger" role="alert">
          <AppIcon name="alert" :size="14" />
          {{ formError }}
        </p>
        <TaskForm
          :task="task"
          submit-label="Save changes"
          :saving="saving"
          :server-errors="serverErrors"
          show-delete
          @submit="saveChanges"
          @cancel="router.push({ name: 'dashboard' })"
          @delete="confirmOpen = true"
        />
      </template>
    </section>
    <ConfirmDialog
      :open="confirmOpen"
      title="Delete this task?"
      message="This action can't be undone. The task will be permanently removed from your list."
      confirm-label="Delete task"
      :loading="deleting"
      @confirm="deleteTask"
      @cancel="confirmOpen = false"
    />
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
.muted {
  color: var(--muted);
}
</style>