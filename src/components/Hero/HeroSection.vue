<script setup>
import { computed, ref, watch } from 'vue'

const checkIn = ref('')
const checkOut = ref('')

const today = computed(() => {
  const date = new Date()
  const localDate = new Date(date.getTime() - date.getTimezoneOffset() * 60_000)
  return localDate.toISOString().slice(0, 10)
})

const checkOutMin = computed(() => {
  if (!checkIn.value) return today.value
  const [year, month, day] = checkIn.value.split('-').map(Number)
  return new Date(Date.UTC(year, month - 1, day + 1)).toISOString().slice(0, 10)
})

watch(checkIn, () => {
  if (checkOut.value && checkOut.value < checkOutMin.value) checkOut.value = ''
})
</script>

<template>
  <section id="home" class="hero">
    <section id="booking" class="stay-search" aria-labelledby="stay-search-title">
      <div class="stay-search-backdrop"></div>
      <div class="stay-search-content">
        <h2 id="stay-search-title">Luxury Stay in Asella</h2>
        <p>Modern rooms, dining, and easy booking in Asella, Ethiopia</p>

        <form class="search-panel" action="#rooms" method="get">
          <label class="search-field">
            <span>Check-in</span>
            <input v-model="checkIn" type="date" name="checkIn" :min="today" required />
          </label>

          <label class="search-field">
            <span>Check-out</span>
            <input v-model="checkOut" type="date" name="checkOut" :min="checkOutMin" required />
          </label>

          <label class="search-field guest-field">
            <span>Adults</span>
            <select name="adults" aria-label="Adults">
              <option value="1">1</option>
              <option value="2">2</option>
              <option value="3">3</option>
              <option value="4">4</option>
            </select>
          </label>

          <label class="search-field guest-field">
            <span>Children</span>
            <select name="children" aria-label="Children">
              <option value="0">0</option>
              <option value="1">1</option>
              <option value="2">2</option>
              <option value="3">3</option>
              <option value="4">4</option>
            </select>
          </label>

          <button type="submit" class="search-button">Search Rooms</button>
        </form>
      </div>
    </section>

    <div class="status-pill">
      <span class="status-dot"></span>
      WELCOME TO ASELLA
    </div>

    <h1>
      Your Stay.<br />
      <span class="muted">Your Comfort.</span><br />
      <span class="accent">Your Experience.</span>
    </h1>

    <p class="hero-description">
      Discover a better way to stay. Experience comfort,
      hospitality, and memorable moments at Soljam Hotel.
    </p>

    <div class="hero-actions">
      <a href="#booking" class="primary-button">Book Your Stay ↗</a>
      <a href="#about" class="secondary-button">Discover More ↓</a>
    </div>

    <div class="hero-bottom">
      <span>ASELLA, ETHIOPIA</span>
      <span>COMFORT · HOSPITALITY · EXPERIENCE</span>
    </div>
  </section>
</template>
