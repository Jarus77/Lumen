<template>
  <div class="draggable-canvas-timeline w-full h-full bg-black relative">
    <!-- Canvas Area (Scrollable with Dotted Grid) -->
    <div
      ref="canvasContainer"
      class="canvas-area absolute inset-0 overflow-auto canvas-dots"
      @scroll="handleScroll"
      style="padding-bottom: 100px;"
    >
      <div
        class="canvas-content relative"
        :style="{
          width: `${requiredCanvasWidth}px`,
          minWidth: '100%',
          minHeight: `${requiredCanvasHeight}px`,
          transform: `scale(${zoomLevel})`,
          transformOrigin: 'top left'
        }"
      >
        <!-- SVG Connection Lines (EXACT Flask specs: Bezier curves, 2px, dashed with glow) -->
        <svg class="absolute top-0 left-0 pointer-events-none" :style="{ width: `${requiredCanvasWidth}px`, height: `${requiredCanvasHeight}px` }">
          <defs>
            <!-- Enhanced glow filter for connection lines -->
            <filter id="connection-glow" x="-50%" y="-50%" width="200%" height="200%">
              <feGaussianBlur in="SourceGraphic" stdDeviation="3" result="blur"/>
              <feColorMatrix in="blur" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 3 0" result="glow"/>
              <feMerge>
                <feMergeNode in="glow"/>
                <feMergeNode in="SourceGraphic"/>
              </feMerge>
            </filter>
          </defs>

          <!-- Draw connection lines between related comments -->
          <g v-for="comment in comments" :key="`connection-${comment.id}`">
            <path
              v-if="comment.parent_id && getCommentById(comment.parent_id)"
              :d="getConnectionPath(getCommentById(comment.parent_id), comment)"
              :stroke="getCommentColor(comment)"
              :stroke-width="isInHoveredThread(comment.id) ? 3 : 2"
              fill="none"
              :stroke-dasharray="isInHoveredThread(comment.id) ? '8 4' : '6 3'"
              class="transition-all duration-300"
              :style="{
                opacity: isInHoveredThread(comment.id) ? 0.9 : 0.5,
                filter: 'url(#connection-glow)',
                strokeLinecap: 'round'
              }"
            />
          </g>
        </svg>

        <!-- Comment Cards (Draggable with Keyboard Navigation) -->
        <div
          v-for="comment in comments"
          :key="comment.id"
          class="comment-card absolute cursor-move transition-all duration-300"
          :class="{
            'dragging': draggingId === comment.id,
            'thread-highlighted': isInHoveredThread(comment.id),
            'keyboard-focused': focusedCommentId === comment.id
          }"
          :style="{
            left: `${comment.canvas_x || getDefaultX(comment)}px`,
            top: `${comment.canvas_y || getDefaultY(comment)}px`,
            width: '320px',
            zIndex: draggingId === comment.id ? 1000 : (isInHoveredThread(comment.id) ? 100 : 1)
          }"
          :data-comment-id="comment.id"
          :tabindex="0"
          role="article"
          :aria-label="`Comment by ${comment.author?.display_name || 'Unknown'} at ${formatTime(comment.timestamp)}: ${comment.text}`"
          @mousedown="startDrag(comment, $event)"
          @mouseenter="handleCommentHover(comment)"
          @mouseleave="handleCommentLeave"
          @keydown="handleCommentKeydown(comment, $event)"
          @focus="focusedCommentId = comment.id"
          @blur="focusedCommentId = null"
        >
          <!-- Thread indicator background glow -->
          <div
            v-if="isInHoveredThread(comment.id)"
            class="absolute inset-0 rounded-flask-lg pointer-events-none"
            :style="{
              background: `radial-gradient(circle at center, ${getCommentColor(comment)}15, transparent 70%)`,
              boxShadow: `0 0 30px ${getCommentColor(comment)}30`
            }"
          ></div>

          <!-- Reply indicator badge -->
          <div
            v-if="comment.parent_id"
            class="absolute -top-3 -left-3 z-10 w-7 h-7 rounded-full flex items-center justify-center shadow-lg transition-all duration-300"
            :class="{ 'scale-125': isInHoveredThread(comment.id) }"
            :style="{
              background: getCommentColor(comment),
              boxShadow: `0 0 ${isInHoveredThread(comment.id) ? '20px' : '10px'} ${getCommentColor(comment)}50`
            }"
          >
            <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
            </svg>
          </div>

          <!-- Card Container (EXACT Flask specs: rgba(255,255,255,0.05) bg, 12px radius, hover translate) -->
          <div
            class="rounded-flask-lg border shadow-2xl backdrop-blur-md transition-all duration-normal relative"
            style="
              background: rgba(255, 255, 255, 0.05);
              border: 1px solid rgba(255, 255, 255, 0.08);
              min-height: 120px;
            "
            :class="{
              'hover:-translate-y-0.5 hover:shadow-flask-card-hover': draggingId !== comment.id,
              'ring-2': isInHoveredThread(comment.id)
            }"
            :style="{
              borderColor: isInHoveredThread(comment.id) ? getCommentColor(comment) : 'rgba(255, 255, 255, 0.08)',
              ringColor: isInHoveredThread(comment.id) ? getCommentColor(comment) : 'transparent'
            }"
          >
            <!-- Drag Handle -->
            <div class="drag-handle px-4 pt-3 pb-2 cursor-move border-b border-gray-800/30 flex items-center justify-between">
              <div class="flex items-center gap-2">
                <!-- Bulk Select Checkbox -->
                <div v-if="bulkSelectMode" @click.stop>
                  <input
                    type="checkbox"
                    :checked="selectedCommentIds.includes(comment.id)"
                    @change="emit('toggle-select', comment.id)"
                    class="w-4 h-4 rounded border-gray-600 bg-gray-700 text-blue-600 focus:ring-2 focus:ring-blue-500 focus:ring-offset-0 cursor-pointer"
                    :aria-label="`Select comment by ${comment.author?.display_name || 'Unknown'}`"
                  />
                </div>

                <!-- Avatar -->
                <div
                  class="w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold text-white flex-shrink-0"
                  :style="{ background: getCommentGradient(comment) }"
                >
                  {{ getAuthorInitial(comment) }}
                </div>
                <div>
                  <p class="text-sm font-semibold text-white">{{ comment.author?.display_name || 'Unknown' }}</p>
                  <p class="text-xs text-gray-500">{{ formatTime(comment.timestamp) }} • {{ getRelativeTime(comment) }}</p>
                </div>
              </div>

              <!-- Action Menu -->
              <div class="relative" @click.stop>
                <button
                  @click="toggleCommentMenu(comment.id)"
                  class="p-1.5 hover:bg-gray-800 rounded transition-colors"
                  title="Comment actions"
                >
                  <svg class="w-4 h-4 text-gray-400" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M10 6a2 2 0 110-4 2 2 0 010 4zM10 12a2 2 0 110-4 2 2 0 010 4zM10 18a2 2 0 110-4 2 2 0 010 4z"/>
                  </svg>
                </button>

                <!-- Dropdown Menu -->
                <div
                  v-if="activeMenuId === comment.id"
                  class="absolute right-0 mt-1 w-40 bg-gray-800 rounded-lg shadow-lg border border-gray-700 z-50 overflow-hidden"
                >
                  <button
                    @click="handleReplyComment(comment)"
                    class="w-full px-4 py-2 text-left text-sm text-gray-300 hover:bg-gray-700 flex items-center gap-2"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
                    </svg>
                    Reply
                  </button>
                  <button
                    @click="showTagSelector(comment)"
                    class="w-full px-4 py-2 text-left text-sm text-gray-300 hover:bg-gray-700 flex items-center gap-2"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
                    </svg>
                    Add Tag
                  </button>
                  <button
                    @click="handleEditComment(comment)"
                    class="w-full px-4 py-2 text-left text-sm text-gray-300 hover:bg-gray-700 flex items-center gap-2"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                    </svg>
                    Edit
                  </button>
                  <button
                    @click="handleDeleteComment(comment)"
                    class="w-full px-4 py-2 text-left text-sm text-red-400 hover:bg-gray-700 flex items-center gap-2"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                    </svg>
                    Delete
                  </button>
                </div>
              </div>
            </div>

            <!-- Card Body -->
            <div class="p-4">
              <!-- Content -->
              <p class="text-sm text-gray-200 mb-3 leading-relaxed whitespace-pre-wrap">{{ comment.text }}</p>

              <!-- Video Thumbnail (if video comment) -->
              <div
                v-if="comment.comment_type === 'video' && comment.recording_url"
                class="mb-3 relative rounded-lg overflow-hidden bg-black group cursor-pointer"
                @click="playVideoComment(comment)"
              >
                <video
                  :src="`http://localhost:5001${comment.recording_url}`"
                  class="w-full h-32 object-cover"
                ></video>
                <div class="absolute inset-0 flex items-center justify-center bg-black/40 opacity-0 group-hover:opacity-100 transition-opacity">
                  <svg class="w-10 h-10 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M6.3 2.841A1.5 1.5 0 004 4.11V15.89a1.5 1.5 0 002.3 1.269l9.344-5.89a1.5 1.5 0 000-2.538L6.3 2.84z"/>
                  </svg>
                </div>
                <div class="absolute bottom-2 right-2 bg-black/75 px-2 py-1 rounded text-xs text-white font-mono">
                  {{ formatDuration(comment.recording_duration) }}
                </div>
              </div>

              <!-- Tags (EXACT Flask specs: glow effect with backdrop-filter) -->
              <div v-if="comment.tags && comment.tags.length > 0" class="flex flex-wrap gap-1.5 mb-2">
                <span
                  v-for="tag in comment.tags"
                  :key="tag.id"
                  class="px-3 py-1 text-xs font-medium text-white backdrop-blur-sm transition-all duration-fast"
                  :style="{
                    backgroundColor: tag.color,
                    borderRadius: '14px',
                    height: '28px',
                    display: 'inline-flex',
                    alignItems: 'center',
                    boxShadow: `0 0 20px ${tag.color}33, 0 0 40px ${tag.color}1a`
                  }"
                >
                  {{ tag.name }}
                </span>
              </div>

              <!-- Tag Selector Dropdown -->
              <div v-if="tagSelectorCommentId === comment.id" class="mt-2 p-2 bg-gray-900 rounded-lg border border-gray-700">
                <p class="text-xs text-gray-400 mb-2">Select a tag:</p>
                <div v-if="availableTags.length === 0" class="text-xs text-gray-500 py-2">
                  No tags available. Create tags first.
                </div>
                <div v-else class="flex flex-wrap gap-1.5">
                  <button
                    v-for="tag in availableTags"
                    :key="tag.id"
                    @click="handleAssignTag(comment, tag)"
                    class="px-3 py-1 text-xs font-medium text-white rounded-full transition-all duration-fast hover:scale-105"
                    :style="{
                      backgroundColor: tag.color,
                      boxShadow: `0 0 15px ${tag.color}33`
                    }"
                  >
                    {{ tag.name }}
                  </button>
                </div>
                <button
                  @click="tagSelectorCommentId = null"
                  class="mt-2 text-xs text-gray-400 hover:text-white transition-colors"
                >
                  Cancel
                </button>
              </div>

              <!-- Reply Button (Flask-style visible button) -->
              <div class="flex items-center gap-2 pt-3 border-t border-gray-800/30 mt-3">
                <button
                  @click.stop="showReplyInterface(comment)"
                  class="flex items-center gap-1.5 px-3 py-1.5 text-xs text-gray-400 hover:text-white transition-colors rounded-lg hover:bg-gray-800"
                >
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
                  </svg>
                  Reply
                </button>
              </div>
            </div>

            <!-- Inline Reply Interface (Flask-style) -->
            <div
              v-if="replyingToId === comment.id"
              class="p-4 border-t border-gray-800/30 bg-gray-900/50"
              @click.stop
            >
              <div class="flex items-center gap-2 mb-2">
                <svg class="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
                </svg>
                <span class="text-xs text-gray-400">Replying to {{ comment.author?.display_name || 'Unknown' }}</span>
              </div>

              <input
                v-model="replyText"
                type="text"
                placeholder="Add your reply.."
                class="w-full px-4 py-2 bg-gray-800 text-white text-sm rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none placeholder-gray-500 mb-3"
                @keyup.enter="submitReply(comment)"
                @click.stop
              />

              <div class="flex items-center justify-between">
                <div class="flex items-center gap-2">
                  <button
                    @click.stop="openVideoRecorder(comment)"
                    class="flex items-center gap-1.5 px-3 py-1.5 bg-red-600 hover:bg-red-700 text-white text-xs rounded-lg transition-colors"
                  >
                    <div class="w-2 h-2 bg-white rounded-full"></div>
                    Record
                  </button>
                  <button
                    class="p-1.5 hover:bg-gray-800 rounded text-gray-400 hover:text-white transition-colors"
                    title="Attach file"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13"/>
                    </svg>
                  </button>
                </div>

                <div class="flex items-center gap-2">
                  <button
                    @click.stop="cancelReply"
                    class="px-3 py-1.5 text-xs text-gray-400 hover:text-white transition-colors"
                  >
                    Cancel
                  </button>
                  <button
                    @click.stop="submitReply(comment)"
                    :disabled="!replyText.trim()"
                    class="px-3 py-1.5 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-700 disabled:cursor-not-allowed text-white text-xs rounded-lg transition-colors"
                  >
                    Send
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-if="comments.length === 0" class="absolute inset-0 flex items-center justify-center pointer-events-none">
          <div class="text-center max-w-md px-6">
            <!-- Animated Icon -->
            <div class="relative mb-6">
              <div class="absolute inset-0 flex items-center justify-center">
                <div class="w-32 h-32 bg-blue-500/10 rounded-full animate-pulse"></div>
              </div>
              <div class="relative">
                <svg class="w-20 h-20 mx-auto text-blue-500/40" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z"/>
                </svg>
              </div>
            </div>

            <!-- Heading -->
            <h3 class="text-2xl font-bold text-white mb-3">
              Your canvas awaits! 🎨
            </h3>

            <!-- Description -->
            <p class="text-gray-400 mb-6 leading-relaxed">
              Start collaborating by adding comments at any point in the video. Your comments will appear on this infinite canvas.
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- Edit Comment Modal -->
    <div
      v-if="editingComment"
      class="fixed inset-0 bg-black/75 backdrop-blur-sm flex items-center justify-center z-50 p-4"
      @click.self="cancelEdit"
    >
      <div class="bg-gray-900 rounded-2xl p-6 max-w-lg w-full border border-gray-800 shadow-2xl">
        <div class="flex items-start justify-between mb-4">
          <h3 class="text-xl font-bold text-white">Edit Comment</h3>
          <button
            @click="cancelEdit"
            class="text-gray-400 hover:text-white transition"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <!-- Edit Textarea -->
        <textarea
          ref="editTextarea"
          v-model="editText"
          class="w-full px-4 py-3 bg-gray-800 text-white rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20 placeholder-gray-500 resize-none"
          rows="4"
          placeholder="Edit your comment..."
          @keydown.ctrl.enter="saveEdit"
          @keydown.meta.enter="saveEdit"
        ></textarea>

        <!-- Action Buttons -->
        <div class="flex items-center justify-between mt-4">
          <p class="text-xs text-gray-500">
            <kbd class="px-2 py-1 bg-gray-800 rounded text-xs">Ctrl</kbd> + <kbd class="px-2 py-1 bg-gray-800 rounded text-xs">Enter</kbd> to save
          </p>
          <div class="flex gap-3">
            <button
              @click="cancelEdit"
              class="px-4 py-2 text-gray-400 hover:text-white transition"
            >
              Cancel
            </button>
            <button
              @click="saveEdit"
              :disabled="!editText.trim()"
              class="px-6 py-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-700 disabled:cursor-not-allowed text-white rounded-lg font-medium transition-colors"
            >
              Save Changes
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick, watch } from 'vue'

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
  },
  availableTags: {
    type: Array,
    default: () => []
  },
  bulkSelectMode: {
    type: Boolean,
    default: false
  },
  selectedCommentIds: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['seek', 'comment-click', 'add-comment', 'edit-comment', 'delete-comment', 'update-position', 'reply-comment', 'assign-tag', 'toggle-select'])

// Refs
const canvasContainer = ref(null)
const editTextarea = ref(null)

// Local state
const commentText = ref('')
const activeMenuId = ref(null)
const editingComment = ref(null)
const editText = ref('')
const replyingToComment = ref(null)
const tagSelectorCommentId = ref(null)
const zoomLevel = ref(1)
const canvasWidth = ref(3000) // Increased width for better horizontal spread
const canvasHeight = ref(800) // Reasonable height for comments

// Thread highlighting state
const hoveredCommentId = ref(null)
const hoveredThreadIds = ref([])

// Reply interface state
const replyingToId = ref(null)
const replyText = ref('')

// Keyboard navigation state
const focusedCommentId = ref(null)

// Drag state
const draggingId = ref(null)
const dragStart = ref({ x: 0, y: 0 })
const dragOffset = ref({ x: 0, y: 0 })

// Computed properties (timeline removed - using parent's TimelineRuler)

// Calculate required canvas height based on comment positions
const requiredCanvasHeight = computed(() => {
  if (!props.comments || props.comments.length === 0) {
    return 600 // Minimum height when no comments
  }

  // Find the maximum Y position among all comments
  const maxY = Math.max(
    ...props.comments.map(comment => (comment.canvas_y || 0)),
    0
  )

  // Add comment card height (min 150px) + bottom padding (200px)
  const calculatedHeight = maxY + 350

  console.log('📏 Canvas height calculation:', {
    commentsCount: props.comments.length,
    maxY,
    calculatedHeight,
    finalHeight: Math.max(calculatedHeight, canvasHeight.value, 600),
    commentPositions: props.comments.map(c => ({ id: c.id, x: c.canvas_x, y: c.canvas_y }))
  })

  // Return max of calculated height, canvasHeight ref, and minimum 600px
  return Math.max(calculatedHeight, canvasHeight.value, 600)
})

// Calculate required canvas width based on comment positions
const requiredCanvasWidth = computed(() => {
  if (!props.comments || props.comments.length === 0) {
    return 3000 // Increased minimum width for better spread
  }

  // Find the maximum X position among all comments
  const maxX = Math.max(
    ...props.comments.map(comment => (comment.canvas_x || getDefaultX(comment))),
    0
  )

  // Add comment card width (320px fixed) + right padding (300px)
  const calculatedWidth = maxX + 620

  console.log('📐 Canvas width calculation:', {
    commentsCount: props.comments.length,
    maxX,
    calculatedWidth,
    finalWidth: Math.max(calculatedWidth, canvasWidth.value, 3000)
  })

  // Return max of calculated width, canvasWidth ref, and minimum 3000px
  return Math.max(calculatedWidth, canvasWidth.value, 3000)
})

// Watch for editing comment and focus textarea
watch(editingComment, async (newVal) => {
  if (newVal) {
    await nextTick()
    editTextarea.value?.focus()
  }
})

// Debug: Watch comments array for changes and log positions
watch(() => props.comments, (newComments) => {
  const threaded = newComments?.filter(c => c.parent_id) || []
  console.log('🔍 DraggableCanvasTimeline: Comments updated:', {
    count: newComments?.length || 0,
    threadedCount: threaded.length,
    comments: newComments?.map(c => ({
      id: c.id,
      text: c.text?.substring(0, 20) + '...',
      timestamp: c.timestamp,
      parent_id: c.parent_id,
      canvas_x: c.canvas_x,
      canvas_y: c.canvas_y,
      calculated_x: getDefaultX(c),
      calculated_y: getDefaultY(c),
      final_x: c.canvas_x || getDefaultX(c),
      final_y: c.canvas_y || getDefaultY(c)
    }))
  })

  // Log thread relationships
  if (threaded.length > 0) {
    console.log('🔗 Comment threads detected:', threaded.map(c => ({
      childId: c.id,
      childText: c.text?.substring(0, 20),
      parentId: c.parent_id,
      parentExists: !!getCommentById(c.parent_id)
    })))
  }
}, { immediate: true, deep: true })

// Helper functions
function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)

  if (mins >= 60) {
    const hours = Math.floor(mins / 60)
    const remainingMins = mins % 60
    return `${hours}:${remainingMins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
  }

  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function formatDuration(seconds) {
  if (!seconds) return '0:00'
  return formatTime(seconds)
}

function getRelativeTime(comment) {
  const created = new Date(comment.created_at)
  const now = new Date()
  const diffMs = now - created
  const diffMins = Math.floor(diffMs / 60000)

  if (diffMins < 1) return 'just now'
  if (diffMins < 60) return `${diffMins}m ago`

  const diffHours = Math.floor(diffMins / 60)
  if (diffHours < 24) return `${diffHours}h ago`

  const diffDays = Math.floor(diffHours / 24)
  return `${diffDays}d ago`
}

function getAuthorInitial(comment) {
  const name = comment.author?.display_name || comment.author?.username || 'U'
  return name.charAt(0).toUpperCase()
}

function getCommentColor(comment) {
  if (comment.tags && comment.tags.length > 0) {
    return comment.tags[0].color
  }
  return '#60A5FA' // Default Flask blue
}

// Get comment by ID
function getCommentById(id) {
  return props.comments.find(c => c.id === id)
}

// Thread highlighting helpers
function getThreadIds(comment) {
  const threadIds = [comment.id]

  // Add parent
  if (comment.parent_id) {
    threadIds.push(comment.parent_id)
    // Get grandparent and beyond
    const parent = getCommentById(comment.parent_id)
    if (parent?.parent_id) {
      threadIds.push(...getThreadIds(parent))
    }
  }

  // Add all children
  const children = props.comments.filter(c => c.parent_id === comment.id)
  children.forEach(child => {
    threadIds.push(...getThreadIds(child))
  })

  return [...new Set(threadIds)] // Remove duplicates
}

function handleCommentHover(comment) {
  hoveredCommentId.value = comment.id
  hoveredThreadIds.value = getThreadIds(comment)
  console.log('🔍 Thread hover:', {
    commentId: comment.id,
    threadIds: hoveredThreadIds.value
  })
}

function handleCommentLeave() {
  hoveredCommentId.value = null
  hoveredThreadIds.value = []
}

function isInHoveredThread(commentId) {
  return hoveredThreadIds.value.includes(commentId)
}

// Generate SVG Bezier curve path between two comments (Flask specs: smooth curves)
function getConnectionPath(fromComment, toComment) {
  const fromX = (fromComment.canvas_x || getDefaultX(fromComment)) + 160 // Center of 320px card
  const fromY = (fromComment.canvas_y || getDefaultY(fromComment)) + 60
  const toX = (toComment.canvas_x || getDefaultX(toComment)) + 160
  const toY = (toComment.canvas_y || getDefaultY(toComment)) + 30

  // Calculate control points for smooth Bezier curve
  const controlX1 = fromX
  const controlY1 = fromY + (toY - fromY) * 0.3
  const controlX2 = toX
  const controlY2 = toY - (toY - fromY) * 0.3

  const path = `M ${fromX} ${fromY} C ${controlX1} ${controlY1}, ${controlX2} ${controlY2}, ${toX} ${toY}`

  console.log(`🔗 Connection path from ${fromComment.id} to ${toComment.id}:`, {
    from: { x: fromX, y: fromY, text: fromComment.text?.substring(0, 15) },
    to: { x: toX, y: toY, text: toComment.text?.substring(0, 15) },
    path
  })

  return path
}

function getCommentGradient(comment) {
  const color = getCommentColor(comment)
  return `linear-gradient(135deg, ${color}, ${adjustBrightness(color, -20)})`
}

function adjustBrightness(color, amount) {
  const hex = color.replace('#', '')
  const r = Math.max(0, Math.min(255, parseInt(hex.substr(0, 2), 16) + amount))
  const g = Math.max(0, Math.min(255, parseInt(hex.substr(2, 2), 16) + amount))
  const b = Math.max(0, Math.min(255, parseInt(hex.substr(4, 2), 16) + amount))
  return `#${r.toString(16).padStart(2, '0')}${g.toString(16).padStart(2, '0')}${b.toString(16).padStart(2, '0')}`
}

function getCommentTimelinePosition(comment) {
  if (props.videoDuration === 0) return 0
  const containerWidth = canvasContainer.value?.offsetWidth || 1000
  return (comment.timestamp / props.videoDuration) * containerWidth
}

function getDefaultX(comment) {
  // Position based on timestamp with better horizontal spread
  if (props.videoDuration === 0) {
    console.log(`📍 getDefaultX: videoDuration is 0, returning 100 for comment ${comment.id}`)
    return 100
  }

  // Use a wider canvas for better horizontal distribution
  const MIN_CANVAS_WIDTH = 3000 // Increased from 2000 for better spread
  const containerWidth = Math.max(canvasContainer.value?.offsetWidth || 1000, MIN_CANVAS_WIDTH)
  const percentage = comment.timestamp / props.videoDuration

  // Use full width (1.0) instead of 0.8 for maximum spread
  // Add a base offset to prevent comments from being too close to the edge
  const BASE_OFFSET = 100
  const USABLE_WIDTH = containerWidth - BASE_OFFSET - 400 // Leave space for card width
  const x = BASE_OFFSET + (percentage * USABLE_WIDTH)

  console.log(`📍 getDefaultX for comment ${comment.id}:`, {
    timestamp: comment.timestamp,
    videoDuration: props.videoDuration,
    containerWidth,
    percentage: (percentage * 100).toFixed(1) + '%',
    finalX: Math.round(x),
    text: comment.text?.substring(0, 20)
  })

  return x
}

function getDefaultY(comment) {
  // Smart canvas layout with collision avoidance
  // Comments at different timestamps should be in different "lanes"

  const CARD_HEIGHT = 180 // Approximate comment card height
  const VERTICAL_SPACING = 40 // Space between cards in the same lane
  const TIME_WINDOW = 30 // Comments within 30 seconds are considered "close"
  const LANE_HEIGHT = CARD_HEIGHT + VERTICAL_SPACING
  const START_Y = 80 // Starting Y position

  // Get all comments sorted by timestamp
  const sortedComments = [...props.comments].sort((a, b) => a.timestamp - b.timestamp)

  // Find which lane this comment should be in
  const commentIndex = sortedComments.findIndex(c => c.id === comment.id)

  // Simple lane assignment: alternate between lanes for nearby comments
  // This creates a flowing, staggered layout
  let lane = 0

  // Check comments that come before this one in time
  const nearbyBefore = sortedComments
    .slice(0, commentIndex)
    .filter(c => Math.abs(c.timestamp - comment.timestamp) < TIME_WINDOW)

  // If there are nearby comments, try to find a free lane
  if (nearbyBefore.length > 0) {
    // Use modulo to cycle through lanes (0, 1, 2)
    lane = nearbyBefore.length % 3
  } else {
    // For comments without nearby predecessors, use index-based lane
    lane = commentIndex % 3
  }

  const y = START_Y + (lane * LANE_HEIGHT)

  console.log(`📍 getDefaultY for comment ${comment.id}:`, {
    timestamp: comment.timestamp,
    commentIndex,
    nearbyBeforeCount: nearbyBefore.length,
    assignedLane: lane,
    finalY: y,
    text: comment.text?.substring(0, 20)
  })

  return y
}

// Timeline interaction (handled by parent TimelineRuler component)

// Comment actions
function handleAddComment() {
  if (!commentText.value.trim()) return

  emit('add-comment', {
    text: commentText.value.trim(),
    timestamp: props.currentTime
  })

  commentText.value = ''
}

function toggleCommentMenu(commentId) {
  activeMenuId.value = activeMenuId.value === commentId ? null : commentId
}

function handleReplyComment(comment) {
  activeMenuId.value = null
  replyingToComment.value = comment

  console.log('💬 Replying to comment:', {
    parentId: comment.id,
    parentText: comment.text?.substring(0, 30),
    timestamp: comment.timestamp
  })

  // Emit reply event to parent to handle UI (show input, set parent_id)
  emit('reply-comment', comment)
}

// Inline reply interface handlers
function showReplyInterface(comment) {
  replyingToId.value = comment.id
  replyText.value = ''
  activeMenuId.value = null
  tagSelectorCommentId.value = null

  console.log('💬 Opening inline reply for comment:', {
    commentId: comment.id,
    text: comment.text?.substring(0, 30)
  })
}

function cancelReply() {
  replyingToId.value = null
  replyText.value = ''
}

async function submitReply(parentComment) {
  if (!replyText.value.trim()) return

  console.log('📤 Submitting reply:', {
    parentId: parentComment.id,
    text: replyText.value.trim(),
    timestamp: parentComment.timestamp
  })

  // Emit to parent component to handle backend submission
  emit('add-comment', {
    text: replyText.value.trim(),
    timestamp: parentComment.timestamp,
    parent_id: parentComment.id
  })

  // Reset reply interface
  replyingToId.value = null
  replyText.value = ''
}

function openVideoRecorder(parentComment) {
  console.log('🎥 Opening video recorder for reply to:', parentComment.id)
  // Emit to parent to open video recorder modal with parent_id
  emit('reply-comment', parentComment)
  replyingToId.value = null
  replyText.value = ''
}

function handleEditComment(comment) {
  activeMenuId.value = null
  editingComment.value = comment
  editText.value = comment.text
}

function handleDeleteComment(comment) {
  activeMenuId.value = null
  const preview = comment.text.substring(0, 50) + (comment.text.length > 50 ? '...' : '')
  if (confirm(`Are you sure you want to delete this comment?\n\n"${preview}"`)) {
    emit('delete-comment', comment.id)
  }
}

function showTagSelector(comment) {
  activeMenuId.value = null
  tagSelectorCommentId.value = comment.id
  console.log('📌 Showing tag selector for comment:', comment.id)
}

function handleAssignTag(comment, tag) {
  console.log('🏷️ Assigning tag to comment:', {
    commentId: comment.id,
    tagId: tag.id,
    tagName: tag.name
  })

  emit('assign-tag', {
    commentId: comment.id,
    tagId: tag.id
  })

  // Close tag selector
  tagSelectorCommentId.value = null
}

function saveEdit() {
  if (!editText.value.trim() || !editingComment.value) return

  emit('edit-comment', {
    id: editingComment.value.id,
    text: editText.value.trim()
  })

  cancelEdit()
}

function cancelEdit() {
  editingComment.value = null
  editText.value = ''
}

function playVideoComment(comment) {
  // Emit event to play video comment in modal
  emit('comment-click', comment)
}

// Drag and drop
function startDrag(comment, event) {
  // Don't drag if clicking on buttons or inputs
  if (event.target.closest('button') || event.target.closest('input') || event.target.closest('textarea')) {
    return
  }

  draggingId.value = comment.id
  const rect = event.currentTarget.getBoundingClientRect()
  dragOffset.value = {
    x: event.clientX - rect.left,
    y: event.clientY - rect.top
  }
  dragStart.value = {
    x: comment.canvas_x || getDefaultX(comment),
    y: comment.canvas_y || getDefaultY(comment)
  }

  document.addEventListener('mousemove', onDrag)
  document.addEventListener('mouseup', stopDrag)

  // Prevent text selection while dragging
  event.preventDefault()
}

function onDrag(event) {
  if (!draggingId.value) return

  const container = canvasContainer.value
  if (!container) return

  const containerRect = container.getBoundingClientRect()
  const scrollLeft = container.scrollLeft
  const scrollTop = container.scrollTop

  const x = (event.clientX - containerRect.left + scrollLeft) / zoomLevel.value - dragOffset.value.x
  const y = (event.clientY - containerRect.top + scrollTop) / zoomLevel.value - dragOffset.value.y

  // Update position temporarily (visual feedback)
  const commentEl = document.querySelector(`[data-comment-id="${draggingId.value}"]`)
  if (commentEl) {
    commentEl.style.left = `${Math.max(0, x)}px`
    commentEl.style.top = `${Math.max(0, y)}px`
  }
}

function stopDrag(event) {
  if (!draggingId.value) return

  const container = canvasContainer.value
  if (!container) return

  const containerRect = container.getBoundingClientRect()
  const scrollLeft = container.scrollLeft
  const scrollTop = container.scrollTop

  const x = Math.max(0, (event.clientX - containerRect.left + scrollLeft) / zoomLevel.value - dragOffset.value.x)
  const y = Math.max(0, (event.clientY - containerRect.top + scrollTop) / zoomLevel.value - dragOffset.value.y)

  // Emit position update
  emit('update-position', {
    commentId: draggingId.value,
    x: Math.round(x),
    y: Math.round(y)
  })

  draggingId.value = null
  document.removeEventListener('mousemove', onDrag)
  document.removeEventListener('mouseup', stopDrag)
}

// Zoom controls
function zoomIn() {
  zoomLevel.value = Math.min(2, zoomLevel.value + 0.1)
}

function zoomOut() {
  zoomLevel.value = Math.max(0.5, zoomLevel.value - 0.1)
}

function resetZoom() {
  zoomLevel.value = 1
}

function handleScroll() {
  // You can add auto-scroll behavior here if needed
}

// Keyboard navigation for comments
function handleCommentKeydown(comment, event) {
  // Don't trigger shortcuts when typing in inputs within the card
  if (['INPUT', 'TEXTAREA'].includes(event.target.tagName)) {
    return
  }

  switch (event.key) {
    case 'Enter':
      // Enter: Seek to comment timestamp
      event.preventDefault()
      emit('seek', comment.timestamp)
      break

    case 'r':
      // R: Reply to comment
      event.preventDefault()
      showReplyInterface(comment)
      break

    case 'e':
      // E: Edit comment
      event.preventDefault()
      handleEditComment(comment)
      break

    case 't':
      // T: Add tag
      event.preventDefault()
      showTagSelector(comment)
      break

    case 'Delete':
    case 'Backspace':
      // Delete/Backspace: Delete comment (with confirmation)
      event.preventDefault()
      handleDeleteComment(comment)
      break

    case 'Escape':
      // Escape: Close menus/selectors
      event.preventDefault()
      activeMenuId.value = null
      tagSelectorCommentId.value = null
      replyingToId.value = null
      break

    case 'ArrowRight':
      // Navigate to next comment (by timestamp)
      event.preventDefault()
      focusNextComment(comment, 1)
      break

    case 'ArrowLeft':
      // Navigate to previous comment (by timestamp)
      event.preventDefault()
      focusNextComment(comment, -1)
      break

    case 'ArrowDown':
      // Navigate to comment below (by Y position)
      event.preventDefault()
      focusCommentByY(comment, 1)
      break

    case 'ArrowUp':
      // Navigate to comment above (by Y position)
      event.preventDefault()
      focusCommentByY(comment, -1)
      break
  }
}

// Navigate to next/previous comment by timestamp
function focusNextComment(currentComment, direction) {
  const sortedComments = [...props.comments].sort((a, b) => a.timestamp - b.timestamp)
  const currentIndex = sortedComments.findIndex(c => c.id === currentComment.id)
  const nextIndex = currentIndex + direction

  if (nextIndex >= 0 && nextIndex < sortedComments.length) {
    const nextComment = sortedComments[nextIndex]
    const commentEl = document.querySelector(`[data-comment-id="${nextComment.id}"]`)
    commentEl?.focus()
  }
}

// Navigate to comment above/below by Y position
function focusCommentByY(currentComment, direction) {
  const currentY = currentComment.canvas_y || getDefaultY(currentComment)
  const THRESHOLD = 50 // px threshold for "same level"

  // Find comments at similar Y position or next level
  const candidates = props.comments
    .filter(c => c.id !== currentComment.id)
    .map(c => ({
      comment: c,
      y: c.canvas_y || getDefaultY(c)
    }))
    .filter(({ y }) => {
      return direction > 0 ? y > currentY + THRESHOLD : y < currentY - THRESHOLD
    })
    .sort((a, b) => direction > 0 ? a.y - b.y : b.y - a.y)

  if (candidates.length > 0) {
    const nextComment = candidates[0].comment
    const commentEl = document.querySelector(`[data-comment-id="${nextComment.id}"]`)
    commentEl?.focus()
  }
}

// Mount logging
onMounted(() => {
  console.log('🎨 DraggableCanvasTimeline mounted:', {
    containerWidth: canvasContainer.value?.offsetWidth,
    containerHeight: canvasContainer.value?.offsetHeight,
    commentsCount: props.comments?.length || 0,
    videoDuration: props.videoDuration
  })
})

// Cleanup
onUnmounted(() => {
  document.removeEventListener('mousemove', onDrag)
  document.removeEventListener('mouseup', stopDrag)
})
</script>

<style scoped>
/* Dotted grid background - Flask.do style */
.canvas-dots {
  background-color: #0A0A0A;
  background-image: radial-gradient(circle, rgba(255, 255, 255, 0.05) 1px, transparent 1px);
  background-size: 28px 28px;
}

.comment-card {
  animation: fadeInScale 0.3s ease-out;
  transition: transform 0.1s ease-out;
}

.comment-card.dragging {
  cursor: move;
  opacity: 0.9;
  transform: scale(1.02);
  z-index: 1000;
}

.drag-handle {
  cursor: move;
}

@keyframes fadeInScale {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* Custom scrollbar */
.canvas-area::-webkit-scrollbar {
  width: 12px;
  height: 12px;
}

.canvas-area::-webkit-scrollbar-track {
  background: #0A0A0A;
}

.canvas-area::-webkit-scrollbar-thumb {
  background: #374151;
  border-radius: 6px;
}

.canvas-area::-webkit-scrollbar-thumb:hover {
  background: #4B5563;
}

/* Keyboard focus indicator */
.comment-card.keyboard-focused {
  outline: 3px solid #60A5FA;
  outline-offset: 4px;
  box-shadow: 0 0 0 4px rgba(96, 165, 250, 0.2), 0 0 30px rgba(96, 165, 250, 0.3);
}

/* Skip focus outline when using mouse */
.comment-card:focus:not(:focus-visible) {
  outline: none;
  box-shadow: none;
}
</style>
