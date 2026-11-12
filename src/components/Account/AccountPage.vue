<script setup>
import { ref } from 'vue'

const signInMessage = ref('')

function submitSignIn() {
  signInMessage.value =
    'Online account sign-in is not available yet. Please contact the hotel for assistance.'
}
</script>

<template>
  <section class="account-page">
    <header class="account-heading">
      <h1>My Account</h1>
      <p>Sign in to manage your stay.</p>
    </header>

    <div class="account-content">
      <form class="account-form" @submit.prevent="submitSignIn">
        <label class="account-field">
          <span>Username or Email Address</span>
          <input
            autocomplete="username"
            name="username"
            placeholder="Enter your username or email"
            required
          />
        </label>

        <label class="account-field">
          <span>Password</span>
          <input
            autocomplete="current-password"
            name="password"
            placeholder="Enter your password"
            required
            type="password"
          />
        </label>

        <div class="account-form-options">
          <label class="remember-option">
            <input name="remember" type="checkbox" />
            <span>Remember me</span>
          </label>
          <a href="mailto:hello@example.com?subject=Password%20assistance">Forgot password?</a>
        </div>

        <button class="account-submit" type="submit">Sign In</button>
        <p v-if="signInMessage" class="account-message" role="status">{{ signInMessage }}</p>
        <p class="account-register">
          Hotel staff? <a href="#dashboard">Open the staff dashboard</a>
        </p>
      </form>
    </div>
  </section>
</template>
