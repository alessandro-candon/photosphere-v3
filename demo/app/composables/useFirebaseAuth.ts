import { computed } from 'vue'
import { navigateTo } from '#imports'
import { useAuthStore } from '../../../ssr/app/stores/auth'
import { DEMO_TOKEN, DEMO_USER } from '../plugins/demo-auth.client'

export const useFirebaseAuth = () => {
  const authStore = useAuthStore()

  const user = computed(() => authStore.user)
  const idToken = computed(() => authStore.idToken)
  const loading = computed(() => authStore.loading)
  const initialized = computed(() => authStore.initialized)
  const isAdmin = computed(() => authStore.isAdmin)
  const canEditAlbums = computed(() => authStore.canEditAlbums)
  const isAuthenticated = computed(() => authStore.isAuthenticated)
  const userEmail = computed(() => authStore.userEmail)

  const ensureDemoSession = (): void => {
    if (!authStore.isAuthenticated) {
      authStore.setSession({ ...DEMO_USER }, DEMO_TOKEN)
      authStore.setCapabilities({ isAdmin: true, canEditAlbums: true })
      authStore.setInitialized(true)
    }
  }

  const loginWithGoogle = async (): Promise<void> => {
    ensureDemoSession()
    await navigateTo('/')
  }

  const logout = async (): Promise<void> => {
    // Static demo stays signed in; redirect to gallery instead of a login screen.
    ensureDemoSession()
    await navigateTo('/')
  }

  const refreshIdToken = async (_forceRefresh = true): Promise<string | null> => {
    ensureDemoSession()
    return DEMO_TOKEN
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
    loginWithGoogle,
    logout,
    refreshIdToken,
  }
}
