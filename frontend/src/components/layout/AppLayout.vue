
<script setup>
// ==========================================
// IMPORTS
// ==========================================
import AppSidebar from '@/components/layout/AppSidebar.vue'
import AppNavbar from '@/components/layout/AppNavbar.vue'
</script>

<template>
  <!-- ======================================
       MAIN APPLICATION SHELL
  ======================================= -->

  <div class="app-shell">

    <!-- Sidebar Navigation -->
    <AppSidebar />

    <!-- Main Application Content -->
    <div class="app-main">

      <!-- Top Navigation Bar -->
      <AppNavbar />

      <!-- Page Content -->
      <main class="app-content">
        <slot />
      </main>

    </div>
  </div>
</template>

<!-- ==========================================
     COMPONENT STYLES
=========================================== -->

<style scoped>
/* Main Application Layout */
.app-shell {
  display: flex;
  min-height: 100vh;
  background: var(--cream);
}

/* Main Content Wrapper */
.app-main {
  display: flex;
  flex: 1;
  flex-direction: column;
  min-width: 0;
}

/* Page Content Area */
.app-content {
  flex: 1;
  padding: 28px 32px 48px;
}
</style>
