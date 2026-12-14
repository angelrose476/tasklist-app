    <script setup>
    import AppIcon from '@/components/layout/AppIcon.vue'
    defineProps({
    // 'success' (green check) for the empty state, 'danger' (red !) for the error state
    tone: { type: String, default: 'success' },
    title: { type: String, required: true },
    message: { type: String, default: '' },
    })
    </script>
    <template>
    <div class="state">
    <span class="state-icon" :class="`tone-${tone}`">
    <AppIcon :name="tone === 'danger' ? 'alert' : 'check'" :size="20" />
    </span>
    <h3 class="state-title">{{ title }}</h3>
    <p v-if="message" class="state-message">{{ message }}</p>
    <div class="state-action"><slot /></div>
    </div>
    </template>
    <style scoped>
    .state {
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 56px 20px;
    text-align: center;
    }
    .state-icon {
    display: grid;
    place-items: center;
    width: 52px;
    height: 52px;
    margin-bottom: 14px;
    border-radius: 14px;
    }
    .tone-success {
    background: var(--green-100);
    color: var(--green-700);
    }
    .tone-danger {
    background: var(--danger-100);
    color: var(--danger);
    }
    .state-title {
    font-size: 16px;
    }
    .state-message {
    margin-top: 4px;
    color: var(--muted);
    }
    .state-action {
    margin-top: 16px;
    }
    </style>