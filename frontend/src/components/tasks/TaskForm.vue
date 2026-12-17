<script setup>
import { computed, reactive, ref, watch } from 'vue'
const props = defineProps({
  // null = create mode. A task object = edit mode (the form is filled with its values).
  task: { type: Object, default: null },
  submitLabel: { type: String, default: 'Save task' },
  saving: { type: Boolean, default: false },
  // Errors that came back from Django, for example { title: ['...'] }
  serverErrors: { type: Object, default: () => ({}) },
  showDelete: { type: Boolean, default: false },
})
// The form only announces what happened. The page decides what to do.
const emit = defineEmits(['submit', 'cancel', 'delete'])
const form = reactive({ title: '', description: '', is_completed: false, due_date: '' })
const localTitleError = ref('')
// Fill (or reset) the form whenever the task prop changes.
watch(
  () => props.task,
  (task) => {
    form.title = task ? task.title : ''
    form.description = task ? task.description : ''
    form.is_completed = task ? task.is_completed : false
    form.due_date = task && task.due_date ? task.due_date : ''
  },
  { immediate: true },
)
const titleError = computed(() => {
  if (localTitleError.value) return localTitleError.value
  const fromServer = props.serverErrors.title
  return Array.isArray(fromServer) ? fromServer[0] : ''
})
function submit() {
  localTitleError.value = form.title.trim() ? '' : 'Please enter a task title.'
  if (localTitleError.value) return
  emit('submit', {
    title: form.title.trim(),
    description: form.description.trim(),
    is_completed: form.is_completed,
    due_date: form.due_date || null, // an empty date input means "no due date"
  })
}
</script>
<template>
  <form novalidate @submit.prevent="submit">
    <div class="field">
      <label for="title">Title *</label>
      <input
        id="title"
        v-model="form.title"
        class="input"
        :class="{ invalid: titleError }"
        placeholder="e.g. Prepare launch checklist"
      />
      <p v-if="titleError" class="field-error">{{ titleError }}</p>
    </div>
    <div class="field">
      <label for="description">Description</label>
      <textarea
        id="description"
        v-model="form.description"
        class="input"
        placeholder="Add a short description (optional)"
      ></textarea>
    </div>
    <!-- Added because the dashboard shows a "Due date" column. It is optional. -->
    <div class="field">
      <label for="due_date">Due date (optional)</label>
      <input id="due_date" v-model="form.due_date" type="date" class="input" />
    </div>
    <label class="check-row">
      <input v-model="form.is_completed" type="checkbox" />
      Mark as completed
    </label>
    <div class="form-actions">
      <button v-if="showDelete" type="button" class="btn delete-btn" @click="emit('delete')">
        Delete task
      </button>
      <span class="spacer"></span>
      <button type="button" class="btn" @click="emit('cancel')">Cancel</button>
      <button type="submit" class="btn btn-primary" :disabled="saving">
        {{ saving ? 'Saving...' : submitLabel }}
      </button>
    </div>
  </form>
</template>
<style scoped>
.check-row {
  display: flex;
  align-items: center;
  gap: 10px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--line);
}
.form-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 20px;
}
.spacer {
  flex: 1;
}
.delete-btn {
  border-color: #f1a9a3;
  color: var(--danger);
}
</style>