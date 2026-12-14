    <script setup>
    import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
    import { useRouter } from 'vue-router'
    import AppIcon from '@/components/layout/AppIcon.vue'
    import StatCard from '@/components/dashboard/StatCard.vue'
    import StateMessage from '@/components/dashboard/StateMessage.vue'
    import TaskSkeleton from '@/components/dashboard/TaskSkeleton.vue'
    import TaskTable from '@/components/dashboard/TaskTable.vue'
    import ConfirmDialog from '@/components/tasks/ConfirmDialog.vue'
    import { useAuthStore } from '@/stores/auth'
    import { useTaskStore } from '@/stores/task'
    const auth = useAuthStore()
    const tasks = useTaskStore()
    const router = useRouter()
    const taskToDelete = ref(null)
    const deleting = ref(false)
    const actionError = ref('')
    // The four screens from the design: loading, error, empty, and the list.
    const showSkeleton = computed(() => !tasks.loaded && !tasks.error)
    const showError = computed(() => !!tasks.error)
    const showEmpty = computed(() => tasks.loaded && tasks.total === 0)
    const subtitle = computed(() => {
    if (showError.value) return "We couldn't load your tasks. Please try again."
    if (showEmpty.value) return 'Your task list is ready when you are.'
    if (tasks.flashMessage) return 'Your latest task is now part of the plan.'
    return "Here's a quick look at what's on your plate."
    })
    // Stat numbers show a dash until the data has arrived.
    const stat = (value) => (tasks.loaded ? value : '-')
    onMounted(() => tasks.fetchTasks())
    onBeforeUnmount(() => tasks.clearFlash()) // the green banner shows only once
    function goToCreate() {
    router.push({ name: 'task-create' })
    }
    function goToEdit(task) {
    router.push({ name: 'task-edit', params: { id: task.id } })
    }
    async function toggle(task) {
    actionError.value = ''
    try {
    await tasks.toggleCompleted(task)
    } catch {
    actionError.value = "We couldn't update that task. Please try again."
    }
    }
    async function confirmDelete() {
    deleting.value = true
    try {
    await tasks.deleteTask(taskToDelete.value.id)
    taskToDelete.value = null
    } catch {
    actionError.value = "We couldn't delete that task. Please try again."
    taskToDelete.value = null
    } finally {
    deleting.value = false
    }
    }
    </script>
    <template>
    <div class="dashboard">
    <header class="dash-head">
    <div>
    <h1 class="page-title">Welcome back, {{ auth.firstName }}</h1>
    <p class="page-subtitle">{{ subtitle }}</p>
    </div>
    <button type="button" class="btn btn-primary" @click="goToCreate">
    <AppIcon name="plus" :size="16" />
    New task
    </button>
    </header>
    <p v-if="tasks.flashMessage" class="banner banner-success" role="status">
    <AppIcon name="check" :size="14" />
    {{ tasks.flashMessage }}
    </p>
    <p v-if="actionError" class="banner banner-danger" role="alert">
    <AppIcon name="alert" :size="14" />
    {{ actionError }}
    </p>
    <div class="stats">
    <StatCard label="Total tasks" :value="stat(tasks.total)" icon="grid" tone="green" />
    <StatCard label="Completed" :value="stat(tasks.completedCount)" icon="check" tone="mint" />
    <StatCard label="Pending" :value="stat(tasks.pendingCount)" icon="clock" tone="amber" />
    </div>
    <section class="card list-card">
    <header class="list-head">
    <h2>Your tasks</h2>
    <span class="count">
    {{ showError ? 'Unavailable' : `${tasks.total} ${tasks.total === 1 ? 'task' : 'tasks'}` }}
    </span>
    </header>
    <TaskSkeleton v-if="showSkeleton" />
    <StateMessage
    v-else-if="showError"
    tone="danger"
    title="We couldn't load your tasks"
    message="Check your connection, then try again."
    >
    <button type="button" class="btn btn-primary" @click="tasks.fetchTasks()">Try again</button>
    </StateMessage>
    <StateMessage
    v-else-if="showEmpty"
    title="All clear for now"
    message="Create your first task and start building momentum."
    >
    <button type="button" class="btn btn-primary" @click="goToCreate">
    Create your first task
    </button>
    </StateMessage>
    <p v-else-if="tasks.filteredItems.length === 0" class="no-match">
    No tasks match "{{ tasks.searchQuery }}".
    </p>
    <div v-else class="table-wrap">
    <TaskTable
    :tasks="tasks.filteredItems"
    @toggle="toggle"
    @edit="goToEdit"
    @remove="(task) => (taskToDelete = task)"
    />
    </div>
    </section>
    <ConfirmDialog
    :open="!!taskToDelete"
    title="Delete this task?"
    message="This action can't be undone. The task will be permanently removed from your list."
    confirm-label="Delete task"
    :loading="deleting"
    @confirm="confirmDelete"
    @cancel="taskToDelete = null"
    />
    </div>
    </template>
    <style scoped>
    .dashboard {
    display: flex;
    flex-direction: column;
    gap: 16px;
    max-width: 980px;
    }
    .dash-head {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 16px;
    }
    .stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    }
    .list-card {
    padding: 8px 8px 12px;
    }
    .list-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    padding: 14px 16px 8px;
    }
    .list-head h2 {
    font-size: 16px;
    }
    .count {
    color: var(--muted);
    font-size: 12px;
    }
    .table-wrap {
    padding: 0 8px;
    }
    .no-match {
    padding: 32px 16px;
    text-align: center;
    color: var(--muted);
    }
    @media (max-width: 700px) {
    .stats {
    grid-template-columns: 1fr;
    }
    }
    </style>
