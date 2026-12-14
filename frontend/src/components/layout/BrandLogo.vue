<script setup>
import AppIcon from '@/components/layout/AppIcon.vue'
defineProps({
 // 'green' on the dashboard, 'amber' on the login and register pages
 tone: { type: String, default: 'green' },
 // true = white text (used on the dark green login panel)
 light: { type: Boolean, default: false },
})
</script>
<template>
 <div class="brand">
 <span class="brand-mark" :class="`tone-${tone}`">
 <AppIcon name="check" :size="18" />
 </span>
 <span class="brand-name" :class="{ light }">TaskList</span>
 </div>
</template>
<style scoped>
.brand {
 display: flex;
 align-items: center;
 gap: 10px;
}
.brand-mark {
 display: grid;
 place-items: center;
 width: 36px;
 height: 36px;
 border-radius: 10px;
 color: var(--white);
}
.tone-green {
 background: var(--green-700);
}
.tone-amber {
 background: var(--amber);
}
.brand-name {
 font-size: 18px;
 font-weight: 700;
}
.brand-name.light {
 color: var(--white);
}
</style>

