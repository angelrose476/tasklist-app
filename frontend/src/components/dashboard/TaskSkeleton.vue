    <template>
    <div class="skeleton" aria-label="Loading tasks" role="status">
        <div v-for="n in 4" :key="n" class="skeleton-row">
    <span class="bar box"></span>
    <span class="bar grow"></span>
    <span class="bar pill"></span>
    <span class="bar date"></span>
    </div>
    </div>
    </template>
    <style scoped>
    .skeleton {
    padding: 8px 20px 20px;
    }
    .skeleton-row {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 14px 0;
    }
    .bar {
    height: 12px;
    border-radius: 6px;
    background: linear-gradient(90deg, #eceeed 25%, #f6f7f6 50%, #eceeed 75%);
    background-size: 200% 100%;
    animation: shimmer 1.4s infinite linear;
    }
    .box {
    width: 16px;
    height: 16px;
    }
    .grow {
    flex: 1;
    }
    .pill {
    width: 70px;
    }
    .date {
    width: 90px;
    }
    @keyframes shimmer {
    to {
    background-position: -200% 0;
    }
    }
    </style>