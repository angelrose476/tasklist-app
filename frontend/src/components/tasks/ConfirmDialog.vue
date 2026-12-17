<script setup>
// A reusable "Are you sure?" pop-up. The parent decides what happens on confirm.
defineProps({
  open: { type: Boolean, default: false },
  title: { type: String, default: 'Are you sure?' },
  message: { type: String, default: '' },
  confirmLabel: { type: String, default: 'Confirm' },
  loading: { type: Boolean, default: false },
})
const emit = defineEmits(['confirm', 'cancel'])
</script>
<template>
  <Teleport to="body">
    <div v-if="open" class="overlay" role="dialog" aria-modal="true" @click.self="emit('cancel')">
      <div class="dialog">
        <span class="dialog-icon">!</span>
        <h3 class="dialog-title">{{ title }}</h3>
        <p class="dialog-message">{{ message }}</p>
        <div class="dialog-actions">
          <button type="button" class="btn" :disabled="loading" @click="emit('cancel')">
            Cancel
          </button>
          <button type="button" class="btn btn-danger" :disabled="loading" @click="emit('confirm')">
            {{ loading ? 'Deleting...' : confirmLabel }}
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>
<style scoped>
.overlay {
  position: fixed;
  inset: 0;
  z-index: 100;
  display: grid;
  place-items: center;
  padding: 16px;
  background: rgba(16, 24, 20, 0.45);
}
.dialog {
  width: min(400px, 100%);
  padding: 22px;
  border-radius: 16px;
  background: var(--white);
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.25);
}
.dialog-icon {
  display: grid;
  place-items: center;
  width: 36px;
  height: 36px;
  margin-bottom: 12px;
  border-radius: 10px;
  background: var(--danger-100);
  color: var(--danger);
  font-weight: 700;
}
.dialog-title {
  font-size: 16px;
}
.dialog-message {
  margin-top: 6px;
  color: var(--muted);
}
.dialog-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 18px;
}
</style>
