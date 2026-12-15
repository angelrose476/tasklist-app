
<script setup>
// ==========================================
// IMPORTS
// ==========================================
import { computed } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'

import AppIcon from '@/components/layout/AppIcon.vue'
import BrandLogo from '@/components/layout/BrandLogo.vue'
import { useAuthStore } from '@/stores/auth'

// ==========================================
// INITIALIZATION
// ==========================================
const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

// ==========================================
// ACTIVE NAVIGATION STATES
// ==========================================

// Highlight Dashboard when the dashboard page is active.
const onDashboard = computed(() => {
  return route.name === 'dashboard'
})

// Keep Create Task highlighted on both
// Create Task and Edit Task pages.
const onTaskForm = computed(() => {
  return (
    route.name === 'task-create' ||
    route.name === 'task-edit'
  )
})

// ==========================================
// LOGOUT FUNCTION
// ==========================================
function logout() {
  auth.logout()
  router.push({ name: 'login' })
}
</script>

<template>
  <!-- ======================================
       SIDEBAR CONTAINER
  ======================================= -->

  <aside class="sidebar">

    <!-- Brand Logo -->
    <BrandLogo class="sidebar-brand" />

    <!-- ======================================
         MAIN NAVIGATION
    ======================================= -->

    <nav
      class="sidebar-nav"
      aria-label="Main navigation"
    >

      <!-- Dashboard Link -->
      <RouterLink
        :to="{ name: 'dashboard' }"
        class="nav-item"
        :class="{ active: onDashboard }"
      >
        <AppIcon name="grid" :size="16" />
        Dashboard
      </RouterLink>

      <!-- Create Task Link -->
      <RouterLink
        :to="{ name: 'task-create' }"
        class="nav-item"
        :class="{ active: onTaskForm }"
      >
        <AppIcon name="plus" :size="16" />
        Create Task
      </RouterLink>

      <!-- Logout Button -->
      <button
        type="button"
        class="nav-item"
        @click="logout"
      >
        <AppIcon name="logout" :size="16" />
        Log out
      </button>

    </nav>
  </aside>
</template>

<!-- ==========================================
     COMPONENT STYLES
=========================================== -->

<style scoped>
/* ==========================================
   SIDEBAR CONTAINER
=========================================== */

.sidebar {
  flex: 0 0 220px;
  padding: 20px 14px;
  background: var(--white);
  border-right: 1px solid var(--line);
}

/* ==========================================
   BRAND LOGO
=========================================== */

.sidebar-brand {
  margin: 0 8px 28px;
}

/* ==========================================
   SIDEBAR NAVIGATION
=========================================== */

.sidebar-nav {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

/* Navigation Items */
.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  width: 100%;
  padding: 10px 12px;

  border: 0;
  border-radius: 10px;

  background: transparent;
  color: var(--ink);

  font-weight: 500;
  text-align: left;
  text-decoration: none;

  cursor: pointer;
  transition: background 0.2s ease, color 0.2s ease;
}

/* Navigation Hover */
.nav-item:hover {
  background: var(--green-50);
}

/* Active Navigation */
.nav-item.active {
  background: var(--green-100);
  color: var(--green-700);
  font-weight: 700;
}
</style>
