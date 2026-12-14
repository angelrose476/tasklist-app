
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
  email: '',
  password: '',
  password2: ''
})

// ==========================================
// FORM STATE
// ==========================================
const fieldErrors = reactive({
  username: '',
  email: '',
  password: '',
  password2: ''
})

const formError = ref('')
const showPassword = ref(false)
const showPassword2 = ref(false)
const loading = ref(false)

// ==========================================
// FORM VALIDATION
// ==========================================
function validate() {
  fieldErrors.username = form.username.trim()
    ? ''
    : 'Please choose a username.'

  fieldErrors.email = /^\S+@\S+\.\S+$/.test(form.email)
    ? ''
    : 'Please enter a valid email address.'

  fieldErrors.password = form.password.length >= 8
    ? ''
    : 'Password must be at least 8 characters.'

  fieldErrors.password2 = form.password2 === form.password
    ? ''
    : 'Passwords do not match.'

  return Object.values(fieldErrors).every(
    (message) => !message
  )
}

// ==========================================
// REGISTRATION SUBMISSION
// ==========================================
async function submit() {
  formError.value = ''

  // Validate form before submitting
  if (!validate()) return

  loading.value = true

  try {
    // Send registration details to authentication store
    await auth.register({
      username: form.username.trim(),
      email: form.email.trim(),
      password: form.password,
      password2: form.password2
    })

    // Redirect to dashboard after successful registration
    router.push({ name: 'dashboard' })

  } catch (error) {
    const data = error.response
      ? error.response.data
      : null

    // Handle Django backend validation errors
    if (data && typeof data === 'object') {

      for (const key of Object.keys(fieldErrors)) {
        if (data[key]) {
          fieldErrors[key] = Array.isArray(data[key])
            ? data[key][0]
            : String(data[key])
        }
      }

      // Display general error if no field errors were returned
      if (!Object.values(fieldErrors).some(Boolean)) {
        formError.value =
          "We couldn't create your account. Please try again."
      }

    } else {
      // Handle server connection errors
      formError.value =
        "We couldn't reach the server. Please try again."
    }

  } finally {
    loading.value = false
  }
}
</script>

<template>
  <AuthShell>

    <!-- ======================================
         REGISTER HEADER
    ======================================= -->
    <h2 class="auth-title">
      Create your account
    </h2>

    <p class="auth-subtitle">
      Create your personal task workspace.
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
         REGISTRATION FORM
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
          placeholder="Choose a username"
          autocomplete="username"
        />

        <p
          v-if="fieldErrors.username"
          class="field-error"
        >
          {{ fieldErrors.username }}
        </p>
      </div>

      <!-- Email Field -->
      <div class="field">
        <label for="email">
          Email
        </label>

        <input
          id="email"
          v-model="form.email"
          type="email"
          class="input"
          :class="{ invalid: fieldErrors.email }"
          placeholder="you@example.com"
          autocomplete="email"
        />

        <p
          v-if="fieldErrors.email"
          class="field-error"
        >
          {{ fieldErrors.email }}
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
            placeholder="Create a password"
            autocomplete="new-password"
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

      <!-- Confirm Password Field -->
      <div class="field">
        <label for="password2">
          Confirm password
        </label>

        <div class="password-wrap">
          <input
            id="password2"
            v-model="form.password2"
            :type="showPassword2 ? 'text' : 'password'"
            class="input"
            :class="{ invalid: fieldErrors.password2 }"
            placeholder="Enter your password again"
            autocomplete="new-password"
          />

          <!-- Toggle Confirm Password Visibility -->
          <button
            type="button"
            class="eye-btn"
            :aria-label="showPassword2 ? 'Hide password' : 'Show password'"
            @click="showPassword2 = !showPassword2"
          >
            <AppIcon
              :name="showPassword2 ? 'eye-off' : 'eye'"
              :size="16"
            />
          </button>
        </div>

        <p
          v-if="fieldErrors.password2"
          class="field-error"
        >
          {{ fieldErrors.password2 }}
        </p>
      </div>

      <!-- ======================================
           CREATE ACCOUNT BUTTON
      ======================================= -->
      <button
        type="submit"
        class="btn btn-primary btn-block"
        :disabled="loading"
      >
        {{ loading ? 'Creating account...' : 'Create account' }}
      </button>

    </form>

    <!-- ======================================
         LOGIN REDIRECT
    ======================================= -->
    <p class="auth-switch">
      Already have an account?

      <RouterLink
        :to="{ name: 'login' }"
        class="link"
      >
        Log in
      </RouterLink>
    </p>

  </AuthShell>
</template>
