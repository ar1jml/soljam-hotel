<script setup>
import { ref } from 'vue'

defineProps({
  darkMode: {
    type: Boolean,
    required: true,
  },
})

const emit = defineEmits(['toggle-theme'])
const menuOpen = ref(false)
</script>

<template>
  <header class="nav-wrapper">
    <nav class="navbar">
      <a href="#home" class="brand">
        <span class="brand-icon">S</span>
        Soljam
      </a>

      <div class="nav-links" :class="{ active: menuOpen }">
        <a href="#rooms" @click="menuOpen = false">Rooms</a>
        <a href="#restaurant" @click="menuOpen = false">Restaurant</a>
        <a href="#experience" @click="menuOpen = false">Experience</a>
        <a href="#about" @click="menuOpen = false">About</a>
        <a href="#blog" @click="menuOpen = false">Blog</a>
        <a href="#contact" @click="menuOpen = false">Contact</a>
      </div>

      <div class="nav-actions">
        <button
          class="theme-toggle"
          :aria-label="darkMode ? 'Switch to light mode' : 'Switch to dark mode'"
          @click="emit('toggle-theme')"
        >
          {{ darkMode ? '☀' : '☾' }}
        </button>

        <a href="#account" class="account-link" aria-label="My Account" title="My Account">
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <circle cx="12" cy="12" r="9.25" />
            <circle cx="12" cy="9" r="3" />
            <path d="M5.8 18.4c1.1-2.5 3.2-3.8 6.2-3.8s5.1 1.3 6.2 3.8" />
          </svg>
        </a>

        <a href="#booking" class="nav-button">Book Now</a>

        <button
          class="menu-toggle"
          :aria-expanded="menuOpen"
          aria-label="Toggle navigation"
          @click="menuOpen = !menuOpen"
        >
          {{ menuOpen ? '✕' : '☰' }}
        </button>
      </div>
    </nav>
  </header>
</template>
