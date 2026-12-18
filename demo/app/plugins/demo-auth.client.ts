import { defineNuxtPlugin } from '#imports'
import { useAuthStore } from '../../../ssr/app/stores/auth'

export const DEMO_USER = {
  uid: 'photosphere-demo-user',
  email: 'demo@photosphere.local',
  displayName: 'Demo User',
  photoURL: null,
} as const

export const DEMO_TOKEN = 'photosphere-static-demo-token'

export default defineNuxtPlugin(() => {
  const authStore = useAuthStore()

  authStore.setSession({ ...DEMO_USER }, DEMO_TOKEN)
  authStore.setCapabilities({
    isAdmin: true,
    canEditAlbums: true,
  })
  authStore.setInitialized(true)

  return {
    provide: {
      firebaseAuth: null,
    },
  }
})
