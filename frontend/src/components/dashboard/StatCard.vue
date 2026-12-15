    <script setup>
        import AppIcon from '@/components/layout/AppIcon.vue'
        defineProps({
            label: { type: String, required: true },
            value: { type: [Number, String], default: '-' },
            icon: { type: String, default: 'grid' },
            // 'green' | 'mint' | 'amber' controls the small icon badge color
            // tone: { type: String, default: 'green' },
            })
            </script>
            <template>
            <div class="stat card">
    <div class="stat-top">
    <span class="stat-label">{{ label }}</span>
    <span class="stat-icon" :class="`tone-${tone}`"><AppIcon :name="icon" :size="14" /></span>
    </div>
    <p class="stat-value">{{ value }}</p>
    </div>
    </template>
    <style scoped>
    .stat {
    padding: 16px 18px;
    }
    .stat-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    }
    .stat-label {
    color: var(--muted);
    }
    .stat-icon {
    display: grid;
    place-items: center;
    width: 28px;
    height: 28px;
    border-radius: 8px;
    }
    .tone-green {
    background: var(--green-100);
    color: var(--green-700);
    }
    .tone-mint {
    background: #d9f7e6;
    color: #1a8a4e;
    }
    .tone-amber {
    background: var(--amber-100);
    color: #a87400;
    }
    .stat-value {
    margin-top: 8px;
    font-size: 30px;
    font-weight: 700;
    }
    </style>
