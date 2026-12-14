
<script setup>
// ==========================================
// IMPORTS
// ==========================================
import { computed } from 'vue'
import { RouterView, useRoute } from 'vue-router'

import AppLayout from '@/components/layout/AppLayout.vue'

// ==========================================
// ROUTER INITIALIZATION
// ==========================================
const route = useRoute()

// ==========================================
// LAYOUT CONFIGURATION
// ==========================================

// Pages with meta.layout = 'app' will use
// the sidebar and navbar from AppLayout.
//
// Login and Register pages will use
// their own authentication layouts.

const usesAppLayout = computed(() => {
  return route.meta.layout === 'app'
})
</script>

<template>
  <!-- ======================================
       APPLICATION LAYOUT
  ======================================= -->

  <AppLayout v-if="usesAppLayout">
    <RouterView />
  </AppLayout>

  <!-- ======================================
       AUTHENTICATION / GUEST LAYOUT
  ======================================= -->

  <RouterView v-else />
</template>

