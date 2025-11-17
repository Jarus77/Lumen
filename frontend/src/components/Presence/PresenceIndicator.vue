<template>
  <!-- Collapsible Active Users Panel -->
  <div
    class="fixed right-6 z-40 transition-all duration-300"
    :class="isCollapsed ? 'top-6' : 'top-6'"
    role="region"
    aria-label="Active users"
  >
    <!-- Collapsed State - Avatar Stack -->
    <div
      v-if="isCollapsed"
      class="flex items-center gap-2 bg-gray-900/95 backdrop-blur-md border border-gray-700 rounded-full px-4 py-2 shadow-2xl cursor-pointer hover:shadow-blue-500/20 transition-all"
      @click="isCollapsed = false"
      role="button"
      :aria-label="`${activeUsers.length} active users. Click to expand.`"
      tabindex="0"
      @keydown.enter="isCollapsed = false"
      @keydown.space.prevent="isCollapsed = false"
    >
      <!-- Avatar Stack -->
      <div class="flex -space-x-2">
        <div
          v-for="(user, index) in activeUsers.slice(0, 3)"
          :key="user.id"
          class="relative"
          :style="{ zIndex: activeUsers.length - index }"
        >
          <div
            class="w-9 h-9 rounded-full flex items-center justify-center text-sm font-bold text-white border-2 border-gray-900 transition-all duration-200 hover:scale-110"
            :style="{
              background: getUserColor(user),
              boxShadow: `0 0 15px ${getUserColor(user)}40`
            }"
            :title="user.display_name || user.username"
          >
            {{ getUserInitial(user) }}
          </div>
          <!-- Online indicator -->
          <div
            class="absolute bottom-0 right-0 w-3 h-3 bg-green-500 rounded-full border-2 border-gray-900"
            :class="{ 'animate-pulse': isUserTyping(user.id) }"
          ></div>
        </div>
      </div>

      <!-- More users indicator -->
      <div
        v-if="activeUsers.length > 3"
        class="w-9 h-9 rounded-full flex items-center justify-center text-xs font-bold text-white bg-gray-700 border-2 border-gray-900"
      >
        +{{ activeUsers.length - 3 }}
      </div>

      <!-- User count -->
      <span class="text-sm font-medium text-white ml-2">
        {{ activeUsers.length }} online
      </span>

      <!-- Expand icon -->
      <svg class="w-4 h-4 text-gray-400 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/>
      </svg>
    </div>

    <!-- Expanded State - Full Panel -->
    <Transition name="panel-expand">
      <div
        v-if="!isCollapsed"
        class="bg-gray-900/95 backdrop-blur-md border border-gray-700 rounded-2xl shadow-2xl overflow-hidden"
        style="width: 320px; max-height: 500px;"
      >
        <!-- Panel Header -->
        <div class="flex items-center justify-between p-4 border-b border-gray-800">
          <div class="flex items-center gap-2">
            <div class="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
            <h3 class="text-white font-semibold">Active Users ({{ activeUsers.length }})</h3>
          </div>
          <button
            @click="isCollapsed = true"
            class="text-gray-400 hover:text-white transition-colors p-1 rounded hover:bg-gray-800"
            aria-label="Collapse active users panel"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 15l7-7 7 7"/>
            </svg>
          </button>
        </div>

        <!-- User List -->
        <div class="overflow-y-auto max-h-96 p-3" style="scrollbar-width: thin;">
          <!-- Current User -->
          <div
            v-if="currentUser"
            class="flex items-center gap-3 p-3 rounded-lg bg-blue-900/20 border border-blue-700/30 mb-2"
          >
            <div class="relative">
              <div
                class="w-11 h-11 rounded-full flex items-center justify-center text-base font-bold text-white border-2 border-blue-500"
                :style="{
                  background: getUserColor(currentUser),
                  boxShadow: `0 0 20px ${getUserColor(currentUser)}60`
                }"
              >
                {{ getUserInitial(currentUser) }}
              </div>
              <div class="absolute bottom-0 right-0 w-3.5 h-3.5 bg-green-500 rounded-full border-2 border-gray-900"></div>
            </div>
            <div class="flex-1 min-w-0">
              <div class="flex items-center gap-2">
                <p class="text-white font-medium truncate">{{ currentUser.display_name || currentUser.username }}</p>
                <span class="px-2 py-0.5 bg-blue-600 text-white text-xs rounded-full">You</span>
              </div>
              <p class="text-xs text-gray-400">{{ currentUser.email }}</p>
            </div>
          </div>

          <!-- Other Active Users -->
          <div
            v-for="user in otherActiveUsers"
            :key="user.id"
            class="flex items-center gap-3 p-3 rounded-lg hover:bg-gray-800 transition-colors cursor-pointer"
          >
            <div class="relative">
              <div
                class="w-11 h-11 rounded-full flex items-center justify-center text-base font-bold text-white border-2 border-gray-700 hover:border-gray-600 transition-all"
                :style="{
                  background: getUserColor(user),
                  boxShadow: `0 0 15px ${getUserColor(user)}40`
                }"
              >
                {{ getUserInitial(user) }}
              </div>
              <div
                class="absolute bottom-0 right-0 w-3.5 h-3.5 bg-green-500 rounded-full border-2 border-gray-900"
                :class="{ 'animate-pulse': isUserTyping(user.id) }"
              ></div>
            </div>
            <div class="flex-1 min-w-0">
              <p class="text-white font-medium truncate">{{ user.display_name || user.username }}</p>
              <p class="text-xs text-gray-400 flex items-center gap-1">
                <span v-if="isUserTyping(user.id)" class="flex items-center gap-1">
                  <span class="w-1 h-1 bg-blue-400 rounded-full animate-bounce" style="animation-delay: 0ms;"></span>
                  <span class="w-1 h-1 bg-blue-400 rounded-full animate-bounce" style="animation-delay: 150ms;"></span>
                  <span class="w-1 h-1 bg-blue-400 rounded-full animate-bounce" style="animation-delay: 300ms;"></span>
                  <span class="ml-1">typing...</span>
                </span>
                <span v-else>Online</span>
              </p>
            </div>
          </div>

          <!-- Empty State -->
          <div v-if="otherActiveUsers.length === 0" class="text-center py-8 text-gray-500">
            <svg class="w-12 h-12 mx-auto mb-3 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"/>
            </svg>
            <p class="text-sm">You're the only one here</p>
            <p class="text-xs mt-1">Share this Flask to collaborate!</p>
          </div>
        </div>

        <!-- Remote Cursors Info (if any) -->
        <div v-if="remoteCursors.length > 0" class="border-t border-gray-800 p-3 bg-gray-800/50">
          <div class="flex items-center gap-2 text-xs text-gray-400">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 15l-2 5L9 9l11 4-5 2zm0 0l5 5M7.188 2.239l.777 2.897M5.136 7.965l-2.898-.777M13.95 4.05l-2.122 2.122m-5.657 5.656l-2.12 2.122"/>
            </svg>
            <span>{{ remoteCursors.length }} active cursor{{ remoteCursors.length > 1 ? 's' : '' }}</span>
          </div>
        </div>
      </div>
    </Transition>
  </div>

  <!-- Remote Cursor Indicators on Canvas -->
  <div
    v-for="cursor in remoteCursors"
    :key="cursor.userId"
    class="fixed pointer-events-none z-50 transition-all duration-100"
    :style="{
      left: `${cursor.x}px`,
      top: `${cursor.y}px`,
      transform: 'translate(-50%, -50%)'
    }"
  >
    <!-- Cursor icon -->
    <svg class="w-6 h-6 drop-shadow-lg" :style="{ color: cursor.color }" fill="currentColor" viewBox="0 0 24 24">
      <path d="M3 3l7.07 16.97 2.51-7.39 7.39-2.51L3 3z"/>
    </svg>
    <!-- User name label -->
    <div
      class="absolute top-6 left-2 px-2 py-1 rounded text-xs font-medium text-white shadow-lg whitespace-nowrap"
      :style="{ backgroundColor: cursor.color }"
    >
      {{ cursor.userName }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  activeUsers: {
    type: Array,
    default: () => []
  },
  currentUser: {
    type: Object,
    default: null
  },
  typingUsers: {
    type: Array,
    default: () => []
  },
  remoteCursors: {
    type: Array,
    default: () => []
  }
})

const isCollapsed = ref(true)

const otherActiveUsers = computed(() => {
  if (!props.currentUser) return props.activeUsers
  return props.activeUsers.filter(user => user.id !== props.currentUser.id)
})

function getUserInitial(user) {
  const name = user.display_name || user.username || 'U'
  return name.charAt(0).toUpperCase()
}

function getUserColor(user) {
  const colors = [
    'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
    'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
    'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)',
    'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
    'linear-gradient(135deg, #30cfd0 0%, #330867 100%)',
    'linear-gradient(135deg, #a8edea 0%, #fed6e3 100%)',
    'linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%)',
    'linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%)',
    'linear-gradient(135deg, #ff6e7f 0%, #bfe9ff 100%)'
  ]
  const index = (user.id || 0) % colors.length
  return colors[index]
}

function isUserTyping(userId) {
  return props.typingUsers.includes(userId)
}
</script>

<style scoped>
.panel-expand-enter-active,
.panel-expand-leave-active {
  transition: all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

.panel-expand-enter-from {
  opacity: 0;
  transform: translateY(-20px) scale(0.95);
}

.panel-expand-leave-to {
  opacity: 0;
  transform: translateY(-10px) scale(0.98);
}

.overflow-y-auto::-webkit-scrollbar {
  width: 6px;
}

.overflow-y-auto::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 3px;
}

.overflow-y-auto::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.2);
  border-radius: 3px;
}

.overflow-y-auto::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.3);
}
</style>
