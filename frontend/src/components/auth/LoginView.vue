<script setup>
import { reactive, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import AuthShell from '@/components/auth/AuthShell.vue'
import AppIcon from '@/components/layout/AppIcon.vue'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()
const form = reactive({ username: '', password: '' })
const fieldErrors = reactive({ username: '', password: '' })
const formError = ref('')
const showPassword = ref(false)
const loading = ref(false)

// Checks the form in the browser before calling the server.
function validate() {
  fieldErrors.username = form.username.trim() ? '' : 'Please check your username.'
  fieldErrors.password = form.password ? '' : 'Password is required.'
  return !fieldErrors.username && !fieldErrors.password
}

async function submit() {
  formError.value = ''
  if (!validate()) return
  loading.value = true
  try {
    await auth.login({ username: form.username.trim(), password: form.password })
    router.push({ name: 'dashboard' })
  } catch (error) {
    const status = error.response ? error.response.status : null
    // 401 = Django says the username or password is wrong.
    formError.value =
      status === 401
        ? "That username or password didn't match. Try again."
        : "We couldn't reach the server. Please try again."
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <AuthShell>
    <h2 class="auth-title">Welcome back</h2>
    <p class="auth-subtitle">Sign in to your TaskList workspace.</p>

    <p v-if="formError" class="auth-alert" role="alert">
      <AppIcon name="alert" :size="14" />
      {{ formError }}
    </p>

    <form novalidate @submit.prevent="submit">
      <div class="field">
        <label for="username">Username</label>
        <input
          id="username"
          v-model="form.username"
          class="input"
          :class="{ invalid: fieldErrors.username }"
          placeholder="Enter your username"
          autocomplete="username"
        />
        <p v-if="fieldErrors.username" class="field-error">{{ fieldErrors.username }}</p>
      </div>

      <div class="field">
        <label for="password">Password</label>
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
          <button
            type="button"
            class="eye-btn"
            :aria-label="showPassword ? 'Hide password' : 'Show password'"
            @click="showPassword = !showPassword"
          >
            <AppIcon :name="showPassword ? 'eye-off' : 'eye'" :size="16" />
          </button>
        </div>
        <p v-if="fieldErrors.password" class="field-error">{{ fieldErrors.password }}</p>
      </div>

      <!-- The design has this link, but the backend has no password reset yet. -->
      <a href="#" class="link forgot" @click.prevent>Forgot password?</a>

      <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
        {{ loading ? 'Logging in...' : 'Log in' }}
      </button>
    </form>

    <p class="auth-switch">
      New to TaskList?
      <RouterLink :to="{ name: 'register' }" class="link">Create an account</RouterLink>
    </p>
  </AuthShell>
</template>