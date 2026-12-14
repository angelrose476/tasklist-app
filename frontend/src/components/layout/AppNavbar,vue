
<script setup>
// ==========================================
// IMPORTS
// ==========================================
import AppIcon from '@/components/layout/AppIcon.vue'

import { useAuthStore } from '@/stores/auth'
import { useTaskStore } from '@/stores/task'

// ==========================================
// STORE INITIALIZATION
// ==========================================
const auth = useAuthStore()
const tasks = useTaskStore()
</script>

<template>
  <!-- ======================================
       NAVBAR CONTAINER
  ======================================= -->

  <header class="navbar">

    <!-- ======================================
         SEARCH SECTION
    ======================================= -->

    <label class="search">
      <AppIcon name="search" :size="16" />

      <!-- Dashboard filters tasks using searchQuery -->
      <input
        v-model="tasks.searchQuery"
        type="search"
        placeholder="Search tasks..."
        aria-label="Search tasks"
      />
    </label>

    <!-- ======================================
         NAVBAR RIGHT SECTION
    ======================================= -->

    <div class="navbar-right">

      <!-- Notification Button -->
      <button
        type="button"
        class="icon-btn"
        aria-label="Notifications"
      >
        <AppIcon name="bell" :size="18" />
      </button>

      <!-- User Profile -->
      <div class="user">

        <!-- User Avatar -->
        <span class="avatar">
          {{ auth.initials }}
        </span>

        <!-- User Display Name -->
        <span class="user-name">
          {{ auth.displayName }}
        </span>

      </div>
    </div>
  </header>
</template>

<!-- ==========================================
     COMPONENT STYLES
=========================================== -->

<style scoped>
/* ==========================================
   NAVBAR CONTAINER
=========================================== */

.navbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;

  height: 64px;
  padding: 0 32px;

  background: var(--white);
  border-bottom: 1px solid var(--line);
}

/* ==========================================
   SEARCH SECTION
=========================================== */

.search {
  display: flex;
  align-items: center;
  gap: 10px;

  width: min(420px, 100%);
  padding: 9px 14px;

  border-radius: 10px;

  background: #f1f3f1;
  color: var(--muted);
}

.search input {
  flex: 1;
  min-width: 0;

  border: 0;
  outline: 0;

  background: transparent;
  color: var(--ink);
  font: inherit;
}

/* ==========================================
   NAVBAR RIGHT SECTION
=========================================== */

.navbar-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

/* ==========================================
   NOTIFICATION BUTTON
=========================================== */

.icon-btn {
  display: grid;
  place-items: center;

  width: 36px;
  height: 36px;

  border: 0;
  border-radius: 50%;

  background: transparent;
  color: var(--ink);

  cursor: pointer;
  transition: background 0.2s ease;
}

.icon-btn:hover {
  background: var(--green-50);
}

/* ==========================================
   USER PROFILE
=========================================== */

.user {
  display: flex;
  align-items: center;
  gap: 10px;

  font-weight: 600;
}

/* User Avatar */
.avatar {
  display: grid;
  place-items: center;

  width: 34px;
  height: 34px;

  border-radius: 50%;

  background: var(--green-100);
  color: var(--green-700);

  font-size: 13px;
  font-weight: 700;
}

/* User Display Name */
.user-name {
  color: var(--ink);
  font-size: 13px;
}

/* ==========================================
   RESPONSIVE DESIGN
=========================================== */

@media (max-width: 600px) {
  .navbar {
    gap: 10px;
    padding: 0 16px;
  }

  .navbar-right {
    gap: 10px;
  }

  .user-name {
    display: none;
  }
}
</style>
