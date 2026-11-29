import { defineStore } from 'pinia'
import { computed, ref } from 'vue'

export interface ClientUser {
  uid: string
  email: string | null
  displayName: string | null
  photoURL: string | null
}

export const useAuthStore = defineStore('auth', () => {
  const user = ref<ClientUser | null>(null)
  const idToken = ref<string | null>(null)
  const loading = ref(false)
  const initialized = ref(false)
  const isAdmin = ref(false)
  const canEditAlbums = ref(false)

  const isAuthenticated = computed(() => Boolean(user.value && idToken.value))
  const userEmail = computed(() => user.value?.email || null)

  const setSession = (nextUser: ClientUser | null, nextToken: string | null) => {
    user.value = nextUser
    idToken.value = nextToken
  }

  const setCapabilities = (caps: { isAdmin: boolean; canEditAlbums: boolean }) => {
    isAdmin.value = caps.isAdmin
    canEditAlbums.value = caps.canEditAlbums
  }

  const setLoading = (value: boolean) => {
    loading.value = value
  }

  const setInitialized = (value: boolean) => {
    initialized.value = value
  }

  const clearSession = () => {
    user.value = null
    idToken.value = null
    isAdmin.value = false
    canEditAlbums.value = false
  }

  return {
    user,
    idToken,
    loading,
    initialized,
    isAdmin,
    canEditAlbums,
    isAuthenticated,
    userEmail,
    setSession,
    setCapabilities,
    setLoading,
    setInitialized,
    clearSession,
  }
})
