export type { HeatmapDataMode, HeatmapPointTuple } from '#shared/constants'
export type { HeatmapApiResponse } from '#shared/types'
export {
  RAW_MODE_MAX_POINTS,
  aggregateViewportHeatmap,
  hasActiveNonSpatialFilters,
  isPointInViewport,
  normalizeViewportBounds,
  type HeatmapAggregationParams,
  type ViewportBounds,
} from '#shared/map-aggregation'
