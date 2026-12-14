
// ==========================================
// IMPORTS
// ==========================================
import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

// Authentication Views
import LoginView from '@/views/auth/LoginView.vue'
import RegisterView from '@/views/auth/RegisterView.vue'

// Application Views
import DashboardView from '@/views/DashboardView.vue'

// Task Views
import CreateTaskView from '@/views/tasks/CreateTaskView.vue'
import EditTaskView from '@/views/tasks/EditTaskView.vue'

// ==========================================
// ROUTE CONFIGURATION
// ==========================================

// Route names are a contract with the whole team.
// Do not rename them without telling everyone:
//
// login
// register
// dashboard
// task-create
// task-edit

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),

  routes: [

    // ----------------------------------------
    // AUTHENTICATION ROUTES
    // ----------------------------------------

    {
      path: '/login',
      name: 'login',
      component: LoginView,
      meta: {
        guestOnly: true
      }
    },

    {
      path: '/register',
      name: 'register',
      component: RegisterView,
      meta: {
        guestOnly: true
      }
    },

    // ----------------------------------------
    // DASHBOARD ROUTE
    // ----------------------------------------

    {
      path: '/',
      name: 'dashboard',
      component: DashboardView,
      meta: {
        requiresAuth: true,
        layout: 'app'
      }
    },

    // ----------------------------------------
    // TASK ROUTES
    // ----------------------------------------

    {
      path: '/tasks/create',
      name: 'task-create',
      component: CreateTaskView,
      meta: {
        requiresAuth: true,
        layout: 'app'
      }
    },

    {
      path: '/tasks/:id/edit',
      name: 'task-edit',
      component: EditTaskView,
      meta: {
        requiresAuth: true,
        layout: 'app'
      }
    },

    // ----------------------------------------
    // CATCH-ALL ROUTE
    // Redirect unknown routes to dashboard
    // ----------------------------------------

    {
      path: '/:pathMatch(.*)*',
      redirect: {
        name: 'dashboard'
      }
    }

  ]
})

// ==========================================
// GLOBAL NAVIGATION GUARD
// ==========================================

// This guard improves navigation.
// It is NOT the security layer.
// Django must still check every API request.

router.beforeEach(async (to) => {
  const auth = useAuthStore()

  // ----------------------------------------
  // PROTECT AUTHENTICATED ROUTES
  // ----------------------------------------

  if (to.meta.requiresAuth && !auth.isLoggedIn) {
    return { name: 'login' }
  }

  // ----------------------------------------
  // REDIRECT AUTHENTICATED USERS
  // AWAY FROM GUEST-ONLY ROUTES
  // ----------------------------------------

  if (to.meta.guestOnly && auth.isLoggedIn) {
    return { name: 'dashboard' }
  }

  // ----------------------------------------
  // RESTORE USER AFTER PAGE REFRESH
  // ----------------------------------------

  // The token may still be saved while
  // the user information is not yet loaded.

  if (auth.isLoggedIn && !auth.user) {
    try {
      await auth.fetchMe()
    } catch {
      // Logout if the saved token is invalid.
      auth.logout()

      return { name: 'login' }
    }
  }

  // Allow navigation if all checks pass.
})

// ==========================================
// EXPORT ROUTER
// ==========================================

export default router
