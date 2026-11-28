import { computed, watch } from 'vue'
import { useRoute } from '#imports'
import { useFilterStore } from '../stores/filters'

export const useGalleryFilters = () => {
  const route = useRoute()
  const filterStore = useFilterStore()

  watch(
    () => ({ path: route.path, query: route.query }),
    (currentRoute) => {
      void filterStore.syncFromRoute(currentRoute)
    },
    { immediate: true, deep: true }
  )

  return {
    filters: computed(() => filterStore.filters),
    applyFilters: filterStore.applyFilters,
    clearAllFilters: filterStore.clearAllFilters,
  }
}
