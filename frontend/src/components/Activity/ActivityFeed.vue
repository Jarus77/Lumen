<template>
  <!-- Activity Feed Bell Icon with Badge -->
  <div class="relative">
    <button
      @click="isOpen = !isOpen"
      class="relative p-2 rounded-lg transition-colors"
      :class="isOpen || hasUnread ? 'bg-gray-100 text-gray-900' : 'text-gray-700 hover:bg-gray-100'"
      title="Activity feed"
      aria-label="Activity feed notifications"
      :aria-expanded="isOpen"
    >
      <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"/>
      </svg>

      <!-- Unread badge -->
      <span
        v-if="unreadCount > 0"
        class="absolute -top-1 -right-1 w-5 h-5 bg-red-500 text-white text-xs font-bold rounded-full flex items-center justify-center animate-pulse"
      >
        {{ unreadCount > 9 ? '9+' : unreadCount }}
      </span>
    </button>

    <!-- Activity Feed Dropdown -->
    <Transition name="dropdown">
      <div
        v-if="isOpen"
        class="absolute right-0 mt-2 w-96 bg-white rounded-xl shadow-2xl border border-gray-200 z-50 overflow-hidden"
        role="dialog"
        aria-label="Activity notifications"
      >
        <!-- Header -->
        <div class="flex items-center justify-between p-4 border-b border-gray-200 bg-gray-50">
          <h3 class="text-lg font-bold text-gray-900">Activity</h3>
          <div class="flex items-center gap-2">
            <button
              v-if="unreadCount > 0"
              @click="markAllAsRead"
              class="text-xs text-blue-600 hover:text-blue-700 font-medium"
            >
              Mark all read
            </button>
            <button
              @click="isOpen = false"
              class="text-gray-400 hover:text-gray-600 transition-colors"
              aria-label="Close activity feed"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
              </svg>
            </button>
          </div>
        </div>

        <!-- Activity List -->
        <div class="max-h-96 overflow-y-auto" style="scrollbar-width: thin;">
          <!-- Activity Items -->
          <div
            v-for="activity in sortedActivities"
            :key="activity.id"
            class="p-4 hover:bg-gray-50 transition-colors cursor-pointer border-b border-gray-100"
            :class="{ 'bg-blue-50': !activity.read }"
            @click="handleActivityClick(activity)"
          >
            <div class="flex gap-3">
              <!-- Icon -->
              <div
                class="flex-shrink-0 w-10 h-10 rounded-full flex items-center justify-center"
                :class="getActivityIconClass(activity.type)"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="getActivityIconPath(activity.type)"/>
                </svg>
              </div>

              <!-- Content -->
              <div class="flex-1 min-w-0">
                <p class="text-sm text-gray-900">
                  <span class="font-semibold">{{ activity.userName }}</span>
                  {{ getActivityText(activity) }}
                </p>
                <p v-if="activity.preview" class="text-sm text-gray-600 mt-1 line-clamp-2">
                  "{{ activity.preview }}"
                </p>
                <p class="text-xs text-gray-500 mt-1">
                  {{ formatTimeAgo(activity.timestamp) }}
                </p>
              </div>

              <!-- Unread indicator -->
              <div v-if="!activity.read" class="flex-shrink-0">
                <div class="w-2 h-2 bg-blue-500 rounded-full"></div>
              </div>
            </div>
          </div>

          <!-- Empty State -->
          <div v-if="activities.length === 0" class="py-12 text-center text-gray-500">
            <svg class="w-16 h-16 mx-auto mb-3 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"/>
            </svg>
            <p class="text-sm">No activity yet</p>
            <p class="text-xs mt-1">Activity will appear here as people collaborate</p>
          </div>
        </div>

        <!-- Footer -->
        <div v-if="activities.length > 0" class="p-3 bg-gray-50 border-t border-gray-200 text-center">
          <button
            @click="clearAll"
            class="text-sm text-gray-600 hover:text-gray-900 font-medium"
          >
            Clear all
          </button>
        </div>
      </div>
    </Transition>

    <!-- Backdrop -->
    <div
      v-if="isOpen"
      class="fixed inset-0 z-40"
      @click="isOpen = false"
      aria-hidden="true"
    ></div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  activities: {
    type: Array,
    default: () => []
    // Format: [{ id, type, userName, userId, timestamp, read, commentText, tagName, etc }]
  }
})

const emit = defineEmits(['mark-read', 'mark-all-read', 'clear-all', 'activity-click'])

const isOpen = ref(false)

const sortedActivities = computed(() => {
  return [...props.activities].sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp))
})

const unreadCount = computed(() => {
  return props.activities.filter(a => !a.read).length
})

const hasUnread = computed(() => unreadCount.value > 0)

function getActivityIconClass(type) {
  const classes = {
    'comment': 'bg-blue-100 text-blue-600',
    'reply': 'bg-purple-100 text-purple-600',
    'tag': 'bg-green-100 text-green-600',
    'view': 'bg-gray-100 text-gray-600',
    'edit': 'bg-yellow-100 text-yellow-600',
    'delete': 'bg-red-100 text-red-600',
    'join': 'bg-indigo-100 text-indigo-600'
  }
  return classes[type] || 'bg-gray-100 text-gray-600'
}

function getActivityIconPath(type) {
  const paths = {
    'comment': 'M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z',
    'reply': 'M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6',
    'tag': 'M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z',
    'view': 'M15 12a3 3 0 11-6 0 3 3 0 016 0z M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z',
    'edit': 'M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z',
    'delete': 'M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16',
    'join': 'M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z'
  }
  return paths[type] || paths['comment']
}

function getActivityText(activity) {
  const texts = {
    'comment': 'commented',
    'reply': 'replied to a comment',
    'tag': `added tag "${activity.tagName}"`,
    'view': 'viewed this Flask',
    'edit': 'edited a comment',
    'delete': 'deleted a comment',
    'join': 'joined the Flask'
  }
  return texts[activity.type] || 'performed an action'
}

function formatTimeAgo(timestamp) {
  const now = new Date()
  const time = new Date(timestamp)
  const diffMs = now - time
  const diffMins = Math.floor(diffMs / 60000)

  if (diffMins < 1) return 'just now'
  if (diffMins < 60) return `${diffMins}m ago`

  const diffHours = Math.floor(diffMins / 60)
  if (diffHours < 24) return `${diffHours}h ago`

  const diffDays = Math.floor(diffHours / 24)
  if (diffDays < 7) return `${diffDays}d ago`

  const diffWeeks = Math.floor(diffDays / 7)
  return `${diffWeeks}w ago`
}

function handleActivityClick(activity) {
  if (!activity.read) {
    emit('mark-read', activity.id)
  }
  emit('activity-click', activity)
  isOpen.value = false
}

function markAllAsRead() {
  emit('mark-all-read')
}

function clearAll() {
  emit('clear-all')
  isOpen.value = false
}
</script>

<style scoped>
/* Dropdown animation */
.dropdown-enter-active,
.dropdown-leave-active {
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.dropdown-enter-from {
  opacity: 0;
  transform: translateY(-10px);
}

.dropdown-leave-to {
  opacity: 0;
  transform: translateY(-5px);
}

/* Custom scrollbar */
.overflow-y-auto::-webkit-scrollbar {
  width: 6px;
}

.overflow-y-auto::-webkit-scrollbar-track {
  background: #f3f4f6;
}

.overflow-y-auto::-webkit-scrollbar-thumb {
  background: #d1d5db;
  border-radius: 3px;
}

.overflow-y-auto::-webkit-scrollbar-thumb:hover {
  background: #9ca3af;
}

/* Line clamp utility */
.line-clamp-2 {
  overflow: hidden;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}
</style>
