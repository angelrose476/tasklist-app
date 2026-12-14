    <script setup>
    import AppIcon from '@/components/layout/AppIcon.vue'
    import { formatDueDate } from '@/utils/formatDueDate'
    defineProps({
    tasks: { type: Array, required: true },
    })
    // The table only announces what the user clicked. DashboardView does the real work.
    const emit = defineEmits(['toggle', 'edit', 'remove'])
    </script>
    <template>
    <table class="table">
    <thead>
    <tr>
    <th>Task</th>
    <th>Status</th>
    <th>Due date</th>
    <th class="actions-col">Actions</th>
    </tr>
    </thead>
    <tbody>
    <tr v-for="task in tasks" :key="task.id">
    <td>
    <label class="task-cell">
    <!-- click.prevent: the checkbox only changes after the server confirms -->
    <input
    type="checkbox"
    class="check"
    :checked="task.is_completed"
    :aria-label="`Mark ${task.title} as ${task.is_completed ? 'pending' : 'completed'}`"
    @click.prevent="emit('toggle', task)"
    />
    <span :class="{ done: task.is_completed }">{{ task.title }}</span>
    </label>
    </td>
    <td>
    <span class="pill" :class="task.is_completed ? 'pill-done' : 'pill-pending'">
    {{ task.is_completed ? 'Completed' : 'Pending' }}
    </span>
    </td>
    <td class="due">{{ formatDueDate(task.due_date) }}</td>
    <td class="actions-col">
    <button
    type="button"
    class="action edit"
    :aria-label="`Edit ${task.title}`"
    @click="emit('edit', task)"
    >
    <AppIcon name="pencil" :size="14" />
    </button>
    <button
    type="button"
    class="action delete"
    :aria-label="`Delete ${task.title}`"
    @click="emit('remove', task)"
    >
    <AppIcon name="trash" :size="14" />
    </button>
    </td>
    </tr>
    </tbody>
    </table>
    </template>
    <style scoped>
    .table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0 6px;
    }
    .table th {
        padding: 10px 14px;
    background: #eef1ee;
    color: var(--muted);
    font-size: 12px;
    font-weight: 600;
    text-align: left; }
    .table td {
    padding: 12px 14px;
    background: var(--white);
    border-top: 1px solid var(--line);
    border-bottom: 1px solid var(--line); }
    .table td:first-child {
    border-left: 1px solid var(--line);
    border-radius: 10px 0 0 10px; }
    .table td:last-child {
    border-right: 1px solid var(--line);
    border-radius: 0 10px 10px 0; }
    .task-cell {
    display: flex;
    align-items: center;
    gap: 12px;
    cursor: pointer; }
    .check {
    width: 16px;
    height: 16px;
    accent-color: var(--green-700); }
    .done {
    color: var(--muted); }
    .pill {
    display: inline-block;
    min-width: 82px;
    padding: 3px 12px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
    text-align: center; }
    .pill-pending {
    background: var(--amber-100);
    color: #8a5a00; }
    .pill-done {
    background: var(--green-100);
    color: var(--green-700); }
    .due {
    white-space: nowrap;
    color: var(--ink); }
    .actions-col {
    width: 96px;
    white-space: nowrap; }
    .action {
        display: inline-grid;
    place-items: center;
    width: 30px;
    height: 30px;
    margin-right: 6px;
    border: 0;
    border-radius: 8px;
    cursor: pointer;
    }
    .edit {
    background: var(--green-100);
    color: var(--ink);
    }
    .delete {
    background: var(--danger-100);
    color: var(--danger);
    }
    </style>