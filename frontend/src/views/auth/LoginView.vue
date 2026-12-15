
<script setup>
// ==========================================
// IMPORTS
// ==========================================
import { reactive, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'

import AuthShell from '@/components/auth/AuthShell.vue'
import AppIcon from '@/components/layout/AppIcon.vue'
import { useAuthStore } from '@/stores/auth'

// ==========================================
// INITIALIZATION
// ==========================================
const auth = useAuthStore()
const router = useRouter()

// ==========================================
// FORM DATA
// ==========================================
const form = reactive({
  username: '',
  password: ''
})

// ==========================================
// FORM STATE
// ==========================================
const fieldErrors = reactive({
  username: '',
  password: ''
})

const formError = ref('')
const showPassword = ref(false)
const loading = ref(false)

// ==========================================
// FORM VALIDATION
// ==========================================
function validate() {
  fieldErrors.username = form.username.trim()
    ? ''
    : 'Please check your username.'

  fieldErrors.password = form.password
    ? ''
    : 'Password is required.'

  return !fieldErrors.username && !fieldErrors.password
}

// ==========================================
// LOGIN SUBMISSION
// ==========================================
async function submit() {
  formError.value = ''

  // Validate form before submitting
  if (!validate()) return

  loading.value = true

  try {
    // Send login credentials to authentication store
    await auth.login({
      username: form.username.trim(),
      password: form.password
    })

    // Redirect to dashboard after successful login
    router.push({ name: 'dashboard' })

  } catch (error) {
    const status = error.response
      ? error.response.status
      : null

    // Handle authentication and server errors
    formError.value = status === 401
      ? "That username or password didn't match. Try again."
      : "We couldn't reach the server. Please try again."

  } finally {
    loading.value = false
  }
}
</script>

<template>
  <AuthShell>
    <!-- ======================================
         LOGIN HEADER
    ======================================= -->
    <h2 class="auth-title">
      Welcome back
    </h2>

    <p class="auth-subtitle">
      Sign in to your TaskList workspace.
    </p>

    <!-- ======================================
         FORM ERROR MESSAGE
    ======================================= -->
    <p
      v-if="formError"
      class="auth-alert"
      role="alert"
    >
      <AppIcon name="alert" :size="14" />
      {{ formError }}
    </p>

    <!-- ======================================
         LOGIN FORM
    ======================================= -->
    <form novalidate @submit.prevent="submit">

      <!-- Username Field -->
      <div class="field">
        <label for="username">
          Username
        </label>

        <input
          id="username"
          v-model="form.username"
          class="input"
          :class="{ invalid: fieldErrors.username }"
          placeholder="Enter your username"
          autocomplete="username"
        />

        <p
          v-if="fieldErrors.username"
          class="field-error"
        >
          {{ fieldErrors.username }}
        </p>
      </div>

      <!-- Password Field -->
      <div class="field">
        <label for="password">
          Password
        </label>

        <div class="password-wrap">
          <input
            id="password"
            v-model="form.password"
            :type="showPassword ? 'text' : 'password'"
            class="input"
            :class="{ invalid: fieldErrors.password }"
            placeholder="Enter your password"
            autocomplete="current-password"
          />

          <!-- Toggle Password Visibility -->
          <button
            type="button"
            class="eye-btn"
            :aria-label="showPassword ? 'Hide password' : 'Show password'"
            @click="showPassword = !showPassword"
          >
            <AppIcon
              :name="showPassword ? 'eye-off' : 'eye'"
              :size="16"
            />
          </button>
        </div>

        <p
          v-if="fieldErrors.password"
          class="field-error"
        >
          {{ fieldErrors.password }}
        </p>
      </div>

      <!-- Forgot Password -->
      <!-- Password reset is not yet implemented in the backend -->
      <a
        href="#"
        class="link forgot"
        @click.prevent
      >
        Forgot password?
      </a>

      <!-- ======================================
           SUBMIT BUTTON
      ======================================= -->
      <button
        type="submit"
        class="btn btn-primary btn-block"
        :disabled="loading"
      >
        {{ loading ? 'Logging in...' : 'Log in' }}
      </button>

    </form>

    <!-- ======================================
         REGISTER REDIRECT
    ======================================= -->
    <p class="auth-switch">
      New to TaskList?

      <RouterLink
        :to="{ name: 'register' }"
        class="link"
      >
        Create an account
      </RouterLink>
    </p>

  </AuthShell>
</template>
