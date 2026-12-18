<template>
  <AppShell
    :authenticated="isAuthenticated"
    :user-email="userEmail"
    :current-path="route.path"
    :theme="theme"
    @logout="logout"
    @toggle-theme="settingsStore.toggleTheme"
  >
    <slot />
  </AppShell>
</template>

<script setup lang="ts">
import { storeToRefs } from 'pinia'
import { useRoute } from '#imports'
import AppShell from '../components/organisms/AppShell.vue'
import { useFirebaseAuth } from '../composables/useFirebaseAuth'
import { useSettingsStore } from '../stores/settings'

const route = useRoute()
const settingsStore = useSettingsStore()
const { theme } = storeToRefs(settingsStore)
const { isAuthenticated, userEmail, logout } = useFirebaseAuth()
</script>
