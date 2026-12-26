<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import AccountPage from './components/Account/AccountPage.vue'
import DashboardPage from './components/Dashboard/DashboardPage.vue'
import HotelContent from './components/HotelContent/HotelContent.vue'
import HeroSection from './components/Hero/HeroSection.vue'
import RestaurantSection from './components/Restaurant/RestaurantSection.vue'
import SiteFooter from './components/Footer/SiteFooter.vue'
import SiteHeader from './components/Navbar/SiteHeader.vue'

const darkMode = ref(false)
const currentPage = ref(getCurrentPage())

function getCurrentPage() {
  if (window.location.hash === '#dashboard') return 'dashboard'
  if (window.location.hash === '#account') return 'account'
  return 'home'
}

function syncPageWithHash() {
  currentPage.value = getCurrentPage()
}

onMounted(() => window.addEventListener('hashchange', syncPageWithHash))
onUnmounted(() => window.removeEventListener('hashchange', syncPageWithHash))
</script>

<template>
  <main :class="{ 'dark-mode': darkMode }">
    <DashboardPage v-if="currentPage === 'dashboard'" />
    <template v-else>
      <SiteHeader :dark-mode="darkMode" @toggle-theme="darkMode = !darkMode" />
      <AccountPage v-if="currentPage === 'account'" />
      <template v-else>
        <HeroSection />
        <HotelContent />
        <RestaurantSection />
        <SiteFooter />
      </template>
    </template>
  </main>
</template>
