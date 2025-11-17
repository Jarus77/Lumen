<template>
  <div class="infinite-canvas-timeline relative w-full h-full overflow-hidden bg-dark-bg canvas-dot-grid">
    <!-- Top Timeline Ruler -->
    <div class="timeline-ruler absolute top-0 left-0 right-0 h-16 bg-gradient-to-b from-dark-elevated/80 to-transparent backdrop-blur-sm z-20 border-b border-dark-border">
      <div class="relative h-full px-4">
        <!-- Time markers -->
        <div class="flex items-center justify-between h-full text-xs text-gray-500 font-medium">
          <template v-for="marker in timeMarkers" :key="marker.time">
            <div class="flex flex-col items-center">
              <span class="text-gray-400">{{ formatTime(marker.time) }}</span>
              <div class="w-px h-2 bg-gray-700 mt-1"></div>
            </div>
          </template>
        </div>

        <!-- Current time indicator on ruler -->
        <div
          class="absolute top-0 bottom-0 w-0.5 bg-red-500 z-10 transition-all duration-100"
          :style="{ left: `${(currentTime / videoDuration) * 100}%` }"
        >
          <!-- Playhead arrow -->
          <div class="absolute -bottom-2 left-1/2 transform -translate-x-1/2 w-0 h-0 border-l-4 border-r-4 border-t-4 border-transparent border-t-red-500"></div>
        </div>
      </div>
    </div>

    <!-- Main Canvas Area -->
    <div
      ref="canvasContainer"
      class="canvas-container absolute inset-0 pt-16 overflow-auto"
      @scroll="handleScroll"
    >
      <div
        class="canvas-content relative"
        :style="{
          width: '100%',
          minHeight: `${canvasHeight}px`,
          paddingTop: '80px',
          paddingBottom: '200px'
        }"
      >
        <!-- SVG Layer for Connector Lines -->
        <svg
          class="absolute inset-0 w-full h-full pointer-events-none z-10"
          :style="{ height: `${canvasHeight}px` }"
        >
          <defs>
            <!-- Gradient definitions for connector lines -->
            <linearGradient id="gradient-blue" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#3B82F6" />
              <stop offset="100%" stop-color="#8B5CF6" />
            </linearGradient>
            <linearGradient id="gradient-pink" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#EC4899" />
              <stop offset="100%" stop-color="#F97316" />
            </linearGradient>
            <linearGradient id="gradient-green" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#10B981" />
              <stop offset="100%" stop-color="#14B8A6" />
            </linearGradient>
          </defs>

          <!-- Connector lines from timeline to comments -->
          <g v-for="comment in positionedComments" :key="`connector-${comment.id}`">
            <path
              v-if="!comment.isReply"
              :d="generateConnectorPath(comment)"
              :stroke="`url(#gradient-${comment.gradientType})`"
              stroke-width="2"
              fill="none"
              stroke-linecap="round"
              class="comment-connector"
              opacity="0.6"
            />
          </g>

          <!-- Thread connection lines (parent to child) -->
          <g v-for="comment in positionedComments.filter(c => c.isReply)" :key="`thread-${comment.id}`">
            <path
              :d="generateThreadConnectorPath(comment)"
              :stroke="`url(#gradient-${comment.gradientType})`"
              stroke-width="2"
              fill="none"
              stroke-linecap="round"
              stroke-dasharray="4 4"
              class="comment-connector"
              opacity="0.4"
            />
          </g>
        </svg>

        <!-- Timeline Markers (attached to ruler, vertical lines) -->
        <div
          v-for="comment in positionedComments"
          :key="`marker-${comment.id}`"
          class="timeline-marker-line absolute top-0 w-0.5 h-24 transition-all duration-300 cursor-pointer animate-marker-appear"
          :style="{
            left: `${(comment.timestamp / videoDuration) * 100}%`,
            background: comment.gradient
          }"
          @click="seekToTime(comment.timestamp)"
        >
          <!-- Marker dot on timeline ruler -->
          <div
            class="timeline-marker-dot animate-pulse-glow"
            :style="{ backgroundColor: comment.color }"
          ></div>
        </div>

        <!-- Comment Cards on Canvas -->
        <div
          v-for="comment in positionedComments"
          :key="`card-${comment.id}`"
          class="comment-card-canvas absolute cursor-move"
          :class="{
            'ring-2 ring-flask-blue': isCommentActive(comment),
            'animate-fade-in-scale': comment.isNew
          }"
          :style="{
            left: `${comment.canvasX}px`,
            top: `${comment.canvasY}px`,
            width: '280px'
          }"
          @mousedown="startDrag(comment, $event)"
          @click="handleCommentClick(comment)"
        >
          <!-- Gradient border effect -->
          <div class="absolute inset-0 rounded-flask-lg bg-gradient-flask opacity-0 group-hover:opacity-100 transition-opacity duration-300 blur-sm -z-10"></div>

          <!-- Numbered badge for parent comments with replies -->
          <div
            v-if="comment.isParent && comment.replyCount > 0"
            class="absolute -top-3 -left-3 w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold text-white shadow-lg z-10"
            :style="{ background: comment.gradient }"
          >
            {{ comment.replyCount + 1 }}
          </div>

          <!-- Card content -->
          <div class="relative bg-gray-900/95 backdrop-blur-md rounded-flask-lg border border-gray-800 p-4 group hover:scale-105 transition-all duration-300 shadow-flask-lg hover:shadow-flask-xl hover:border-gray-700">
            <!-- Header -->
            <div class="flex items-start justify-between mb-3">
              <div class="flex items-center gap-2">
                <div class="flask-avatar" :style="{ backgroundImage: comment.authorGradient }">
                  {{ comment.authorInitial }}
                </div>
                <div>
                  <p class="text-sm font-semibold text-white">{{ comment.authorName }}</p>
                  <p class="text-xs text-gray-500">{{ formatTime(comment.timestamp) }}</p>
                </div>
              </div>
              <!-- Status badge or reply indicator -->
              <span
                v-if="comment.is_resolved"
                class="px-2 py-0.5 bg-flask-green text-white text-xs rounded-full flex items-center gap-1"
              >
                <svg class="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
                </svg>
                Done
              </span>
              <span
                v-else-if="comment.isReply"
                class="px-2 py-0.5 bg-gray-700 text-gray-300 text-xs rounded-full flex items-center gap-1"
              >
                <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
                </svg>
                Reply
              </span>
            </div>

            <!-- Comment text -->
            <p class="text-sm text-gray-300 mb-3 line-clamp-3">{{ comment.text }}</p>

            <!-- Video thumbnail if video comment -->
            <div v-if="comment.comment_type === 'video' && comment.recording_url" class="mb-3 relative group/video">
              <div class="relative bg-black rounded-lg overflow-hidden">
                <video
                  :src="`http://localhost:5001${comment.recording_url}`"
                  class="w-full h-32 object-cover"
                ></video>
                <div class="absolute inset-0 bg-black/40 group-hover/video:bg-black/60 transition flex items-center justify-center">
                  <div class="w-12 h-12 bg-white/20 backdrop-blur-sm rounded-full flex items-center justify-center group-hover/video:scale-110 transition">
                    <svg class="w-6 h-6 text-white ml-1" fill="currentColor" viewBox="0 0 20 20">
                      <path d="M6.3 2.841A1.5 1.5 0 004 4.11V15.89a1.5 1.5 0 002.3 1.269l9.344-5.89a1.5 1.5 0 000-2.538L6.3 2.84z"/>
                    </svg>
                  </div>
                </div>
              </div>
            </div>

            <!-- Tags -->
            <div v-if="comment.tags && comment.tags.length > 0" class="flex flex-wrap gap-1 mb-3">
              <span
                v-for="tag in comment.tags"
                :key="tag.id"
                class="tag-pill"
                :style="{ backgroundColor: tag.color }"
              >
                {{ tag.name }}
              </span>
            </div>

            <!-- Reactions -->
            <div v-if="comment.reactions && comment.reactions.length > 0" class="flex items-center gap-1 mb-3">
              <button
                v-for="reaction in comment.reactions"
                :key="reaction.emoji"
                class="px-2 py-1 bg-gray-700 hover:bg-gray-600 rounded-full text-xs transition hover-glow-blue"
              >
                {{ reaction.emoji }} {{ reaction.count }}
              </button>
            </div>

            <!-- Actions -->
            <div class="flex items-center gap-2 text-xs pt-3 border-t border-gray-700">
              <button class="text-gray-400 hover:text-white transition flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
                </svg>
                Reply
              </button>
              <button
                v-if="!comment.is_resolved"
                class="text-gray-400 hover:text-flask-green transition flex items-center gap-1"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                </svg>
                Resolve
              </button>
              <span v-if="comment.replies && comment.replies.length > 0" class="text-gray-500 ml-auto">
                {{ comment.replies.length }} {{ comment.replies.length === 1 ? 'reply' : 'replies' }}
              </span>
            </div>
          </div>
        </div>

        <!-- Add Comment Button (floats on canvas) -->
        <button
          class="add-comment-fab absolute animate-fade-in"
          :style="{
            left: `${(currentTime / videoDuration) * 100}%`,
            top: '150px'
          }"
          @click="$emit('add-comment')"
        >
          <div class="fab bg-flask-blue hover:bg-blue-600 hover-glow-blue">
            <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
            </svg>
          </div>
          <span class="absolute -bottom-8 left-1/2 transform -translate-x-1/2 text-xs text-gray-500 whitespace-nowrap">
            {{ formatTime(currentTime) }}
          </span>
        </button>
      </div>
    </div>

    <!-- Mini map / Overview (bottom right corner) -->
    <div class="absolute bottom-4 right-4 w-64 h-16 bg-dark-elevated/90 backdrop-blur-sm rounded-flask border border-dark-border p-2 z-30 animate-fade-in">
      <div class="relative w-full h-full bg-gray-900 rounded">
        <!-- Mini timeline -->
        <div
          v-for="comment in positionedComments"
          :key="`mini-${comment.id}`"
          class="absolute top-0 bottom-0 w-1 rounded-full"
          :style="{
            left: `${(comment.timestamp / videoDuration) * 100}%`,
            backgroundColor: comment.color
          }"
        ></div>
        <!-- Viewport indicator -->
        <div
          class="absolute top-0 bottom-0 border-2 border-flask-blue rounded"
          :style="{
            left: `${viewportPosition.left}%`,
            width: `${viewportPosition.width}%`
          }"
        ></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'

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

const emit = defineEmits(['seek', 'add-comment', 'comment-click', 'comment-moved'])

// Refs
const canvasContainer = ref(null)
const canvasHeight = ref(2000)
const isDragging = ref(false)
const draggedComment = ref(null)
const dragOffset = ref({ x: 0, y: 0 })

// Gradient colors for visual variety
const gradients = {
  blue: 'linear-gradient(135deg, #3B82F6, #8B5CF6)',
  pink: 'linear-gradient(135deg, #EC4899, #F97316)',
  green: 'linear-gradient(135deg, #10B981, #14B8A6)',
  orange: 'linear-gradient(135deg, #F97316, #EF4444)',
  purple: 'linear-gradient(135deg, #8B5CF6, #EC4899)'
}

const colors = {
  blue: '#3B82F6',
  pink: '#EC4899',
  green: '#10B981',
  orange: '#F97316',
  purple: '#8B5CF6'
}

// Compute time markers for ruler
const timeMarkers = computed(() => {
  const markers = []
  const interval = Math.ceil(props.videoDuration / 10) // ~10 markers
  for (let i = 0; i <= props.videoDuration; i += interval) {
    markers.push({ time: i })
  }
  return markers
})

// Position comments spatially on canvas
const positionedComments = computed(() => {
  if (!props.comments.length) return []

  // Separate top-level comments and replies
  const topLevelComments = props.comments.filter(c => !c.parent_id)
  const threadMap = new Map()

  // Build thread map
  topLevelComments.forEach((comment, index) => {
    const replies = props.comments.filter(c => c.parent_id === comment.id)
    threadMap.set(comment.id, {
      parent: comment,
      replies: replies,
      index: index
    })
  })

  const positioned = []

  topLevelComments.forEach((comment, index) => {
    const thread = threadMap.get(comment.id)
    const replies = thread.replies || []

    // Calculate X position based on timestamp
    const timelinePercent = (comment.timestamp / props.videoDuration) * 100

    // Calculate Y position (stagger vertically to avoid overlap)
    const baseY = 150
    const verticalSpacing = 350
    const row = index % 3

    // Assign gradient color based on index
    const gradientTypes = ['blue', 'pink', 'green', 'orange', 'purple']
    const gradientType = gradientTypes[index % gradientTypes.length]

    // Add parent comment
    positioned.push({
      ...comment,
      canvasX: (comment.canvasX !== undefined) ? comment.canvasX : (timelinePercent * (canvasContainer.value?.offsetWidth || 1000) / 100),
      canvasY: (comment.canvasY !== undefined) ? comment.canvasY : (baseY + (row * verticalSpacing)),
      gradient: gradients[gradientType],
      gradientType: gradientType,
      color: colors[gradientType],
      authorInitial: comment.author?.display_name?.charAt(0).toUpperCase() || 'U',
      authorName: comment.author?.display_name || 'Unknown',
      authorGradient: `linear-gradient(135deg, ${colors[gradientType]}, ${colors[gradientTypes[(index + 1) % gradientTypes.length]]})`,
      replyCount: replies.length,
      isParent: true
    })

    // Add reply comments positioned relative to parent
    replies.forEach((reply, replyIndex) => {
      const replyGradientType = gradientTypes[(index + replyIndex + 1) % gradientTypes.length]
      positioned.push({
        ...reply,
        canvasX: (reply.canvasX !== undefined) ? reply.canvasX : ((timelinePercent * (canvasContainer.value?.offsetWidth || 1000) / 100) + 320 + (replyIndex * 40)),
        canvasY: (reply.canvasY !== undefined) ? reply.canvasY : (baseY + (row * verticalSpacing) + 80 + (replyIndex * 60)),
        gradient: gradients[replyGradientType],
        gradientType: replyGradientType,
        color: colors[replyGradientType],
        authorInitial: reply.author?.display_name?.charAt(0).toUpperCase() || 'U',
        authorName: reply.author?.display_name || 'Unknown',
        authorGradient: `linear-gradient(135deg, ${colors[replyGradientType]}, ${colors[gradientTypes[(index + replyIndex + 2) % gradientTypes.length]]})`,
        parentId: comment.id,
        isReply: true
      })
    })
  })

  return positioned
})

// Viewport position for minimap
const viewportPosition = computed(() => {
  if (!canvasContainer.value) return { left: 0, width: 100 }

  const scrollLeft = canvasContainer.value.scrollLeft
  const containerWidth = canvasContainer.value.offsetWidth
  const scrollWidth = canvasContainer.value.scrollWidth

  return {
    left: (scrollLeft / scrollWidth) * 100,
    width: (containerWidth / scrollWidth) * 100
  }
})

// Methods
function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function generateConnectorPath(comment) {
  // Create a curved path from timeline ruler to comment card
  const rulerY = 64 // Height of ruler
  const timelineX = (comment.timestamp / props.videoDuration) * (canvasContainer.value?.offsetWidth || 1000)
  const cardX = comment.canvasX + 140 // Center of card (width 280 / 2)
  const cardY = comment.canvasY + 80 // Top of canvas area

  // Bezier curve for smooth connection
  const controlY1 = rulerY + 40
  const controlY2 = cardY - 40

  return `
    M ${timelineX} ${rulerY}
    C ${timelineX} ${controlY1}, ${cardX} ${controlY2}, ${cardX} ${cardY}
  `
}

function generateThreadConnectorPath(replyComment) {
  // Find parent comment
  const parent = positionedComments.value.find(c => c.id === replyComment.parentId)
  if (!parent) return ''

  // Connect from right side of parent card to left side of reply card
  const startX = parent.canvasX + 280 // Right edge of parent card
  const startY = parent.canvasY + 100 // Middle of parent card
  const endX = replyComment.canvasX // Left edge of reply card
  const endY = replyComment.canvasY + 100 // Middle of reply card

  // Smooth curve
  const midX = (startX + endX) / 2

  return `
    M ${startX} ${startY}
    Q ${midX} ${startY}, ${midX} ${(startY + endY) / 2}
    Q ${midX} ${endY}, ${endX} ${endY}
  `
}

function seekToTime(timestamp) {
  emit('seek', timestamp)
}

function handleCommentClick(comment) {
  emit('comment-click', comment)
  seekToTime(comment.timestamp)
}

function isCommentActive(comment) {
  return Math.abs(comment.timestamp - props.currentTime) < 1
}

function handleScroll() {
  // Could emit scroll position for syncing
}

// Drag functionality
function startDrag(comment, event) {
  if (event.button !== 0) return // Only left click

  isDragging.value = true
  draggedComment.value = comment
  dragOffset.value = {
    x: event.clientX - comment.canvasX,
    y: event.clientY - comment.canvasY + canvasContainer.value.scrollTop
  }

  document.addEventListener('mousemove', handleDrag)
  document.addEventListener('mouseup', stopDrag)
}

function handleDrag(event) {
  if (!isDragging.value || !draggedComment.value) return

  draggedComment.value.canvasX = event.clientX - dragOffset.value.x
  draggedComment.value.canvasY = event.clientY - dragOffset.value.y + canvasContainer.value.scrollTop - 80
}

function stopDrag() {
  if (draggedComment.value) {
    emit('comment-moved', {
      id: draggedComment.value.id,
      x: draggedComment.value.canvasX,
      y: draggedComment.value.canvasY
    })
  }

  isDragging.value = false
  draggedComment.value = null

  document.removeEventListener('mousemove', handleDrag)
  document.removeEventListener('mouseup', stopDrag)
}

// Auto-scroll to current time
watch(() => props.currentTime, (newTime) => {
  if (!canvasContainer.value) return

  const scrollX = (newTime / props.videoDuration) * canvasContainer.value.scrollWidth
  const containerWidth = canvasContainer.value.offsetWidth

  // Keep playhead in center of viewport
  if (scrollX < canvasContainer.value.scrollLeft || scrollX > canvasContainer.value.scrollLeft + containerWidth) {
    canvasContainer.value.scrollTo({
      left: scrollX - containerWidth / 2,
      behavior: 'smooth'
    })
  }
})

onMounted(() => {
  // Calculate initial canvas height based on comments
  if (props.comments.length > 0) {
    const maxY = Math.max(...props.comments.map((c, i) => 150 + (i % 3) * 350))
    canvasHeight.value = Math.max(2000, maxY + 500)
  }
})

onUnmounted(() => {
  document.removeEventListener('mousemove', handleDrag)
  document.removeEventListener('mouseup', stopDrag)
})
</script>

<style scoped>
.infinite-canvas-timeline {
  position: relative;
}

.canvas-container {
  scroll-behavior: smooth;
}

.canvas-container::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

.canvas-container::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}

.canvas-container::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.2);
}

.comment-card-canvas {
  z-index: 20;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.comment-card-canvas:hover {
  z-index: 30;
}

.timeline-marker-line {
  z-index: 15;
}

.add-comment-fab {
  z-index: 25;
  transform: translateX(-50%);
}
</style>
