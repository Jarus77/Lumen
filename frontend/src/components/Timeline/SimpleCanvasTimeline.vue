<template>
  <div class="simple-canvas-timeline w-full h-full bg-black relative overflow-hidden">
    <!-- Dotted Canvas Grid -->
    <div class="canvas-area absolute inset-0 overflow-auto canvas-dots">
      <div class="relative w-full min-h-full p-8 pb-40">
        <!-- Comment Cards -->
        <div
          v-for="(comment, index) in positionedComments"
          :key="comment.id"
          class="comment-card absolute cursor-pointer transform hover:scale-105 transition-transform duration-200"
          :style="{
            left: `${comment.x}px`,
            top: `${comment.y}px`,
            width: '300px'
          }"
          @click="emit('comment-click', comment)"
        >
          <!-- Card Container -->
          <div class="bg-gray-900/95 backdrop-blur-md rounded-xl border border-gray-800 p-4 shadow-2xl hover:border-gray-700 hover:shadow-blue-900/20">
            <!-- Header -->
            <div class="flex items-start justify-between mb-3">
              <div class="flex items-center gap-2">
                <!-- Avatar -->
                <div
                  class="w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold text-white"
                  :style="{ background: getCommentGradient(comment) }"
                >
                  {{ getAuthorInitial(comment) }}
                </div>
                <div>
                  <p class="text-sm font-semibold text-white">{{ comment.author?.display_name || 'Unknown' }}</p>
                  <p class="text-xs text-gray-500">{{ formatTime(comment.timestamp) }}</p>
                </div>
              </div>

              <!-- Action Menu -->
              <div class="relative" @click.stop>
                <button
                  @click="toggleCommentMenu(comment.id)"
                  class="p-1 hover:bg-gray-800 rounded transition-colors"
                  title="Comment actions"
                >
                  <svg class="w-5 h-5 text-gray-400" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M10 6a2 2 0 110-4 2 2 0 010 4zM10 12a2 2 0 110-4 2 2 0 010 4zM10 18a2 2 0 110-4 2 2 0 010 4z"/>
                  </svg>
                </button>

                <!-- Dropdown Menu -->
                <div
                  v-if="activeMenuId === comment.id"
                  class="absolute right-0 mt-1 w-40 bg-gray-800 rounded-lg shadow-lg border border-gray-700 z-50 overflow-hidden"
                >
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

            <!-- Content -->
            <p class="text-sm text-gray-300 mb-3 line-clamp-4">{{ comment.text }}</p>

            <!-- Video Thumbnail (if video comment) -->
            <div
              v-if="comment.comment_type === 'video' && comment.recording_url"
              class="mb-3 relative rounded-lg overflow-hidden bg-black group cursor-pointer"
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
            </div>

            <!-- Tags -->
            <div v-if="comment.tags && comment.tags.length > 0" class="flex flex-wrap gap-1.5">
              <span
                v-for="tag in comment.tags"
                :key="tag.id"
                class="px-3 py-1 rounded-full text-xs font-medium text-white"
                :style="{ backgroundColor: tag.color }"
              >
                {{ tag.name }}
              </span>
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
              Be the first to comment!
            </h3>

            <!-- Description -->
            <p class="text-gray-400 mb-6 leading-relaxed">
              Add your feedback, ideas, or questions at any point in the video. Your comments will appear on the timeline for easy collaboration.
            </p>

            <!-- Instructions -->
            <div class="space-y-3 text-sm text-gray-500">
              <div class="flex items-start gap-3 text-left">
                <div class="flex-shrink-0 w-6 h-6 bg-blue-600 rounded-full flex items-center justify-center text-white font-bold text-xs">
                  1
                </div>
                <p class="flex-1">
                  <span class="text-gray-300 font-medium">Play the video</span> to find the moment you want to comment on
                </p>
              </div>
              <div class="flex items-start gap-3 text-left">
                <div class="flex-shrink-0 w-6 h-6 bg-blue-600 rounded-full flex items-center justify-center text-white font-bold text-xs">
                  2
                </div>
                <p class="flex-1">
                  <span class="text-gray-300 font-medium">Pause or click the timeline</span> at the exact timestamp
                </p>
              </div>
              <div class="flex items-start gap-3 text-left">
                <div class="flex-shrink-0 w-6 h-6 bg-blue-600 rounded-full flex items-center justify-center text-white font-bold text-xs">
                  3
                </div>
                <p class="flex-1">
                  <span class="text-gray-300 font-medium">Type your comment</span> in the box below and hit Enter
                </p>
              </div>
            </div>

            <!-- Visual Hint -->
            <div class="mt-8 flex items-center justify-center gap-2 text-blue-400 animate-bounce">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3"/>
              </svg>
              <span class="text-sm font-medium">Start typing below</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Fixed Comment Input Box at Bottom (Flask.do Style) -->
      <div class="absolute bottom-0 left-0 right-0 bg-black/80 backdrop-blur-md border-t border-gray-800 z-30">
        <div class="max-w-4xl mx-auto px-6 py-4">
          <div class="flex items-center gap-3">
            <!-- Comment Input -->
            <div class="flex-1 relative">
              <input
                v-model="commentText"
                type="text"
                placeholder="Leave your comment without any limitation."
                class="w-full px-4 py-3 bg-gray-900/50 text-white rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20 placeholder-gray-500"
                @keyup.enter="handleAddComment"
              />
            </div>

            <!-- Add Comment Button -->
            <button
              @click="handleAddComment"
              :disabled="!commentText.trim()"
              class="px-6 py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-700 disabled:cursor-not-allowed text-white rounded-lg font-medium transition-colors duration-200 flex items-center gap-2"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
              </svg>
              <span class="hidden sm:inline">Add Comment</span>
            </button>
          </div>

          <!-- Current Time Display -->
          <div class="mt-2 flex items-center gap-2 text-xs text-gray-400">
            <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
            </svg>
            <span class="font-medium">
              Comment will be added at
              <span class="text-blue-400">{{ formatTime(currentTime) }}</span>
            </span>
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
import { ref, computed } from 'vue'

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

const emit = defineEmits(['seek', 'comment-click', 'add-comment', 'edit-comment', 'delete-comment'])

// Local state
const commentText = ref('')
const activeMenuId = ref(null)
const editingComment = ref(null)
const editText = ref('')

// Position comments on canvas
const positionedComments = computed(() => {
  return props.comments.map((comment, index) => {
    // X position based on timestamp (horizontal placement)
    const timePercent = (comment.timestamp / props.videoDuration) * 100
    const xPos = (timePercent / 100) * 1200 // Scale to wider canvas

    // Y position - stack comments vertically with some spacing
    const yPos = 100 + (index * 220) // 220px spacing between cards

    return {
      ...comment,
      x: xPos,
      y: yPos
    }
  })
})

// Helper functions
function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function getAuthorInitial(comment) {
  const name = comment.author?.display_name || comment.author?.username || 'U'
  return name.charAt(0).toUpperCase()
}

function getCommentColor(comment) {
  if (comment.tags && comment.tags.length > 0) {
    return comment.tags[0].color
  }
  return '#3B82F6' // Default blue
}

function getCommentGradient(comment) {
  const color = getCommentColor(comment)
  return `linear-gradient(135deg, ${color}, ${adjustBrightness(color, -20)})`
}

function adjustBrightness(color, amount) {
  // Simple brightness adjustment
  const hex = color.replace('#', '')
  const r = Math.max(0, Math.min(255, parseInt(hex.substr(0, 2), 16) + amount))
  const g = Math.max(0, Math.min(255, parseInt(hex.substr(2, 2), 16) + amount))
  const b = Math.max(0, Math.min(255, parseInt(hex.substr(4, 2), 16) + amount))
  return `#${r.toString(16).padStart(2, '0')}${g.toString(16).padStart(2, '0')}${b.toString(16).padStart(2, '0')}`
}

function handleAddComment() {
  if (!commentText.value.trim()) return

  emit('add-comment', {
    text: commentText.value.trim(),
    timestamp: props.currentTime
  })

  // Clear input after emitting
  commentText.value = ''
}

function toggleCommentMenu(commentId) {
  if (activeMenuId.value === commentId) {
    activeMenuId.value = null
  } else {
    activeMenuId.value = commentId
  }
}

function handleEditComment(comment) {
  activeMenuId.value = null
  editingComment.value = comment
  editText.value = comment.text
}

function handleDeleteComment(comment) {
  activeMenuId.value = null

  const preview = comment.text.substring(0, 50) + (comment.text.length > 50 ? '...' : '')
  if (confirm('Are you sure you want to delete this comment?\n\n"' + preview + '"')) {
    emit('delete-comment', comment.id)
  }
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
</script>

<style scoped>
/* Dotted grid background - Flask.do style */
.canvas-dots {
  background-color: #0A0A0A;
  background-image: radial-gradient(circle, rgba(255, 255, 255, 0.05) 1px, transparent 1px);
  background-size: 28px 28px;
}

.line-clamp-4 {
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.comment-card {
  animation: fadeInScale 0.3s ease-out;
}

@keyframes fadeInScale {
  from {
    opacity: 0;
    transform: scale(0.9);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}
</style>
