
<script setup>
import BrandLogo from '@/components/layout/BrandLogo.vue'
</script>

<template>
  <div class="auth-page">
    <div class="auth-card">

      <!-- Left: Branding and Hero Section -->
      <section class="auth-hero">
        <BrandLogo tone="amber" light />

        <h1 class="hero-title">
          A clear plan.<br />
          A better day.
        </h1>

        <p class="hero-text">
          Organize the work that matters, keep progress visible,
          and make each day feel more manageable.
        </p>

        <div class="focus-card">
          <p class="focus-label">TODAY'S FOCUS</p>

          <p class="focus-item">
            <span class="dot dot-green"></span>
            Prepare the weekly plan
          </p>

          <p class="focus-item">
            <span class="dot dot-amber"></span>
            Send project update
          </p>
        </div>
      </section>

      <!-- Right: Authentication Form Section -->
      <section class="auth-form-panel">
        <div class="auth-form-inner">
          <slot />
        </div>
      </section>

    </div>
  </div>
</template>

<!-- Component-specific styles -->
<style scoped>
/* Main Layout */
.auth-page {
  display: grid;
  place-items: center;
  min-height: 100vh;
  padding: 24px;
  background: linear-gradient(
    135deg,
    #0a3d2b 0%,
    #1f6b4a 55%,
    #4c8f5f 100%
  );
}

/* Authentication Card */
.auth-card {
  display: grid;
  grid-template-columns: 1fr 1fr;
  width: min(1000px, 100%);
  min-height: 520px;
  overflow: hidden;
  border-radius: 24px;
  background: var(--cream);
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.3);
}

/* Hero Section */
.auth-hero {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 16px;
  padding: 48px;
  color: var(--white);
  background: rgba(6, 63, 43, 0.82);
}

.hero-title {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 38px;
  line-height: 1.1;
}

.hero-text {
  max-width: 320px;
  color: rgba(255, 255, 255, 0.85);
}

/* Today's Focus Card */
.focus-card {
  margin-top: 12px;
  padding: 16px;
  border-radius: 14px;
  color: var(--ink);
  background: var(--white);
}

.focus-label {
  margin-bottom: 8px;
  color: var(--muted);
  font-size: 11px;
  letter-spacing: 0.06em;
}

.focus-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 4px 0;
}

.dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.dot-green {
  background: var(--green-100);
}

.dot-amber {
  background: var(--amber-100);
}

/* Authentication Form Section */
.auth-form-panel {
  display: grid;
  align-items: center;
  padding: 48px;
}

.auth-form-inner {
  width: 100%;
  max-width: 340px;
  margin: 0 auto;
}

/* Responsive Layout */
@media (max-width: 800px) {
  .auth-card {
    grid-template-columns: 1fr;
  }

  .auth-hero {
    display: none;
  }
}

@media (max-width: 480px) {
  .auth-page {
    padding: 12px;
  }

  .auth-card {
    border-radius: 16px;
  }

  .auth-form-panel {
    padding: 32px 20px;
  }
}
</style>

<!-- Shared authentication styles -->
<style>
/* Titles and Subtitles */
.auth-title {
  font-size: 26px;
  font-weight: 700;
}

.auth-subtitle {
  margin: 4px 0 20px;
  color: var(--muted);
}

/* Error Alert */
.auth-alert {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 16px;
  padding: 10px 12px;
  border-radius: 10px;
  color: var(--danger);
  background: var(--danger-100);
  font-size: 13px;
}

/* Password Input */
.password-wrap {
  position: relative;
}

.password-wrap .input {
  padding-right: 42px;
}

/* Password Visibility Button */
.eye-btn {
  position: absolute;
  top: 50%;
  right: 10px;
  display: grid;
  place-items: center;
  width: 28px;
  height: 28px;
  border: 0;
  border-radius: 6px;
  color: var(--muted);
  background: transparent;
  transform: translateY(-50%);
  cursor: pointer;
}

/* Forgot Password */
.forgot {
  display: inline-block;
  margin: -4px 0 16px;
  font-size: 13px;
}

/* Login and Register Switch */
.auth-switch {
  display: flex;
  justify-content: space-between;
  margin-top: 18px;
  color: var(--muted);
  font-size: 13px;
}
</style>
