<template>
  <div
    class="timeline-ruler w-full relative"
    style="background-color: var(--flask-bg); border-bottom: 1px solid rgba(255, 255, 255, 0.08);"
    role="navigation"
    aria-label="Video timeline with comment markers"
  >
    <!-- EXACT Flask Timeline: 60px ruler + 40px markers -->
    <div class="relative px-6" style="height: 60px;" role="slider" aria-label="Video timeline" :aria-valuenow="currentTime" :aria-valuemin="0" :aria-valuemax="videoDuration" tabindex="0" @keydown="handleTimelineKeydown">
      <!-- Progress Bar (EXACT Flask specs: 6px height, brand gradient) -->
      <div class="absolute bottom-2 left-6 right-6 h-1.5 rounded-full overflow-hidden" style="background: rgba(255, 255, 255, 0.1);">
        <div
          class="h-full transition-all duration-100"
          :style="{
            width: `${currentTimePercent}%`,
            background: 'linear-gradient(90deg, #EC4899 0%, #F97316 25%, #10B981 75%, #3B82F6 100%)'
          }"
        ></div>
      </div>

      <!-- Time markers (EXACT Flask specs: every 15s, 11px monospace) -->
      <div class="flex items-end justify-between h-full pb-2">
        <div
          v-for="marker in timeMarkers"
          :key="marker"
          class="flex flex-col items-center font-mono"
          style="font-size: 11px; color: rgba(255, 255, 255, 0.4);"
        >
          <span>{{ formatTime(marker) }}</span>
          <div class="w-px h-2 mt-1" style="background: rgba(255, 255, 255, 0.2);"></div>
        </div>
      </div>

      <!-- Current time playhead -->
      <div
        class="absolute bottom-0 top-0 w-0.5 bg-red-500 z-10 transition-all duration-100"
        :style="{ left: `${currentTimePercent}%` }"
      >
        <div class="absolute top-0 left-1/2 transform -translate-x-1/2 w-3 h-3 bg-red-500 rounded-full border-2 border-white"></div>
      </div>

      <!-- Comment markers (Enhanced with glow effects and hover states) -->
      <template v-for="(group, timestamp) in groupedComments" :key="`group-${timestamp}`">
        <!-- Single comment marker -->
        <div
          v-if="group.length === 1"
          class="absolute bottom-0 cursor-pointer transition-all duration-300 marker-single"
          :class="{ 'marker-hovered': hoveredTimestamp === timestamp }"
          :style="{
            left: `${(parseFloat(timestamp) / videoDuration) * 100}%`,
            width: hoveredTimestamp === timestamp ? '6px' : '5px',
            height: hoveredTimestamp === timestamp ? '36px' : '32px',
            background: getCommentGradient(group[0]),
            boxShadow: hoveredTimestamp === timestamp
              ? `0 0 20px ${getCommentColor(group[0])}80, 0 0 40px ${getCommentColor(group[0])}40`
              : `0 0 10px ${getCommentColor(group[0])}60, 0 4px 6px rgba(0, 0, 0, 0.3)`,
            borderRadius: '3px 3px 0 0',
            transform: hoveredTimestamp === timestamp ? 'translateY(-2px)' : 'translateY(0)'
          }"
          role="button"
          :aria-label="`Comment at ${formatTime(parseFloat(timestamp))} by ${group[0].author?.display_name || 'Unknown'}`"
          tabindex="0"
          @click="emit('seek', parseFloat(timestamp))"
          @keydown.enter="emit('seek', parseFloat(timestamp))"
          @keydown.space.prevent="emit('seek', parseFloat(timestamp))"
          @mouseenter="handleMarkerHover(timestamp, $event)"
          @mouseleave="handleMarkerLeave"
        >
        </div>

        <!-- Numbered badge for multiple comments -->
        <div
          v-else
          class="absolute bottom-0 cursor-pointer transition-all duration-300 flex items-center justify-center font-semibold marker-badge"
          :class="{ 'marker-hovered': hoveredTimestamp === timestamp }"
          :style="{
            left: `${(parseFloat(timestamp) / videoDuration) * 100}%`,
            transform: hoveredTimestamp === timestamp
              ? 'translateX(-50%) translateY(-4px) scale(1.15)'
              : 'translateX(-50%) translateY(0) scale(1)',
            width: '32px',
            height: '32px',
            borderRadius: '50%',
            background: hoveredTimestamp === timestamp
              ? 'linear-gradient(135deg, rgba(96, 165, 250, 0.3), rgba(59, 130, 246, 0.2))'
              : 'rgba(255, 255, 255, 0.12)',
            border: hoveredTimestamp === timestamp
              ? '2px solid rgba(96, 165, 250, 0.6)'
              : '1.5px solid rgba(255, 255, 255, 0.25)',
            fontSize: '14px',
            fontWeight: '700',
            color: '#FFFFFF',
            boxShadow: hoveredTimestamp === timestamp
              ? '0 0 30px rgba(96, 165, 250, 0.6), 0 4px 12px rgba(0, 0, 0, 0.4)'
              : '0 0 15px rgba(96, 165, 250, 0.3), 0 2px 8px rgba(0, 0, 0, 0.3)'
          }"
          role="button"
          :aria-label="`${group.length} comments at ${formatTime(parseFloat(timestamp))}`"
          tabindex="0"
          @click="emit('seek', parseFloat(timestamp))"
          @keydown.enter="emit('seek', parseFloat(timestamp))"
          @keydown.space.prevent="emit('seek', parseFloat(timestamp))"
          @mouseenter="handleMarkerHover(timestamp, $event)"
          @mouseleave="handleMarkerLeave"
        >
          {{ group.length }}
        </div>
      </template>

      <!-- Floating Tooltip -->
      <Transition name="tooltip-fade">
        <div
          v-if="hoveredTimestamp !== null && groupedComments[hoveredTimestamp]"
          class="fixed z-50 pointer-events-none"
          :style="{
            left: `${tooltipPosition.x}px`,
            top: `${tooltipPosition.y}px`,
            transform: 'translate(-50%, -100%)'
          }"
        >
          <div class="bg-gray-900 text-white px-4 py-2 rounded-lg shadow-2xl border border-gray-700 max-w-xs">
            <div class="flex items-center gap-2 mb-1">
              <svg class="w-3.5 h-3.5 text-blue-400" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
              </svg>
              <span class="text-xs font-mono text-gray-400">{{ formatTime(parseFloat(hoveredTimestamp)) }}</span>
              <span
                v-if="groupedComments[hoveredTimestamp][0].tags && groupedComments[hoveredTimestamp][0].tags.length > 0"
                class="px-2 py-0.5 rounded-full text-xs font-medium"
                :style="{
                  backgroundColor: groupedComments[hoveredTimestamp][0].tags[0].color,
                  boxShadow: `0 0 10px ${groupedComments[hoveredTimestamp][0].tags[0].color}40`
                }"
              >
                {{ groupedComments[hoveredTimestamp][0].tags[0].name }}
              </span>
            </div>
            <p class="text-sm leading-relaxed">{{ getTooltipText(groupedComments[hoveredTimestamp]) }}</p>
            <div class="text-xs text-gray-500 mt-1">
              {{ groupedComments[hoveredTimestamp][0].author?.display_name || 'Unknown' }}
            </div>
          </div>
          <!-- Tooltip arrow -->
          <div class="absolute left-1/2 bottom-0 transform -translate-x-1/2 translate-y-full">
            <div class="w-0 h-0 border-l-6 border-r-6 border-t-6 border-transparent border-t-gray-900"></div>
          </div>
        </div>
      </Transition>

      <!-- Clickable timeline for seeking -->
      <div
        class="absolute inset-0 cursor-pointer"
        @click="handleTimelineClick"
      ></div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'

const props = defineProps({
  comments: {
    type: Array,
    default: () => []
  },
  currentTime: {
    type: Number,
    default: 0
  },
  videoDuration: {
    type: Number,
    default: 600
  }
})

const emit = defineEmits(['seek'])

// Hover state for tooltip
const hoveredTimestamp = ref(null)
const tooltipPosition = ref({ x: 0, y: 0 })

// Computed values
const currentTimePercent = computed(() => {
  if (props.videoDuration === 0) return 0
  return (props.currentTime / props.videoDuration) * 100
})

// EXACT Flask specs: time markers every 15 seconds
const timeMarkers = computed(() => {
  const markers = []
  const interval = 15 // 15 seconds as per Flask design specs
  for (let i = 0; i <= props.videoDuration; i += interval) {
    markers.push(i)
  }
  // Always include the last timestamp
  if (markers[markers.length - 1] !== props.videoDuration) {
    markers.push(props.videoDuration)
  }
  return markers
})

// Group comments by timestamp for numbered badges
const groupedComments = computed(() => {
  const groups = {}
  props.comments.forEach(comment => {
    // Round timestamp to nearest second to group similar timestamps
    const roundedTime = Math.floor(comment.timestamp)
    if (!groups[roundedTime]) {
      groups[roundedTime] = []
    }
    groups[roundedTime].push(comment)
  })
  return groups
})

// Helper functions
function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function getCommentColor(comment) {
  if (comment.tags && comment.tags.length > 0) {
    return comment.tags[0].color
  }
  return '#3B82F6' // Default blue
}

function getCommentGradient(comment) {
  const color = getCommentColor(comment)
  return `linear-gradient(180deg, ${color}, ${adjustBrightness(color, -20)})`
}

function adjustBrightness(color, amount) {
  const hex = color.replace('#', '')
  const r = Math.max(0, Math.min(255, parseInt(hex.substr(0, 2), 16) + amount))
  const g = Math.max(0, Math.min(255, parseInt(hex.substr(2, 2), 16) + amount))
  const b = Math.max(0, Math.min(255, parseInt(hex.substr(4, 2), 16) + amount))
  return `#${r.toString(16).padStart(2, '0')}${g.toString(16).padStart(2, '0')}${b.toString(16).padStart(2, '0')}`
}

function handleTimelineClick(event) {
  const rect = event.currentTarget.getBoundingClientRect()
  const x = event.clientX - rect.left
  const percentage = x / rect.width
  const time = percentage * props.videoDuration
  emit('seek', time)
}

function handleMarkerHover(timestamp, event) {
  hoveredTimestamp.value = timestamp
  const rect = event.currentTarget.getBoundingClientRect()
  tooltipPosition.value = {
    x: rect.left + rect.width / 2,
    y: rect.top - 10
  }
}

function handleMarkerLeave() {
  hoveredTimestamp.value = null
}

function getTooltipText(group) {
  if (group.length === 1) {
    const comment = group[0]
    const preview = comment.text.substring(0, 80) + (comment.text.length > 80 ? '...' : '')
    return preview
  } else {
    return `${group.length} comments at this timestamp`
  }
}

// Keyboard navigation for timeline
function handleTimelineKeydown(event) {
  const SEEK_AMOUNT = 5 // seconds

  switch (event.key) {
    case 'ArrowLeft':
      // Seek backwards 5 seconds
      event.preventDefault()
      emit('seek', Math.max(0, props.currentTime - SEEK_AMOUNT))
      break

    case 'ArrowRight':
      // Seek forwards 5 seconds
      event.preventDefault()
      emit('seek', Math.min(props.videoDuration, props.currentTime + SEEK_AMOUNT))
      break

    case 'Home':
      // Jump to start
      event.preventDefault()
      emit('seek', 0)
      break

    case 'End':
      // Jump to end
      event.preventDefault()
      emit('seek', props.videoDuration)
      break

    case ' ':
      // Space: Toggle play/pause (let parent handle this)
      event.preventDefault()
      break
  }
}
</script>

<style scoped>
.timeline-ruler {
  user-select: none;
}

/* Tooltip fade transition */
.tooltip-fade-enter-active,
.tooltip-fade-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.tooltip-fade-enter-from {
  opacity: 0;
  transform: translate(-50%, -95%);
}

.tooltip-fade-leave-to {
  opacity: 0;
  transform: translate(-50%, -105%);
}

/* Enhanced marker effects */
.marker-single,
.marker-badge {
  will-change: transform, box-shadow, width, height;
}

.marker-single:hover,
.marker-badge:hover {
  filter: brightness(1.1);
}
</style>
