<template>
  <Transition name="slide-left">
    <div
      v-if="show"
      class="fixed top-0 right-0 h-full w-96 bg-gray-900 border-l border-gray-800 shadow-2xl z-50 flex flex-col"
    >
      <!-- Header -->
      <div class="flex items-center justify-between p-6 border-b border-gray-800">
        <h2 class="text-xl font-bold text-white flex items-center gap-2">
          <svg class="w-5 h-5 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/>
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
          </svg>
          Settings
        </h2>
        <button
          @click="$emit('close')"
          class="text-gray-400 hover:text-white transition-colors"
          aria-label="Close settings"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
          </svg>
        </button>
      </div>

      <!-- Content -->
      <div class="flex-1 overflow-y-auto p-6 space-y-6" style="scrollbar-width: thin;">
        <!-- Comment Settings -->
        <div>
          <h3 class="text-lg font-semibold text-white mb-3 flex items-center gap-2">
            <svg class="w-5 h-5 text-purple-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z"/>
            </svg>
            Comment Settings
          </h3>

          <!-- Default Comment Type -->
          <div class="space-y-2">
            <label class="block text-sm font-medium text-gray-400">Default Comment Type</label>
            <div class="flex gap-2">
              <button
                @click="settings.defaultCommentType = 'text'"
                class="flex-1 px-4 py-2 rounded-lg font-medium text-sm transition-all"
                :class="settings.defaultCommentType === 'text' ? 'bg-blue-600 text-white' : 'bg-gray-800 text-gray-400 hover:bg-gray-700'"
              >
                Text
              </button>
              <button
                @click="settings.defaultCommentType = 'video'"
                class="flex-1 px-4 py-2 rounded-lg font-medium text-sm transition-all"
                :class="settings.defaultCommentType === 'video' ? 'bg-blue-600 text-white' : 'bg-gray-800 text-gray-400 hover:bg-gray-700'"
              >
                Video
              </button>
            </div>
          </div>

          <!-- Auto-play Comments -->
          <div class="mt-4">
            <label class="flex items-center justify-between cursor-pointer">
              <div>
                <div class="text-sm font-medium text-white">Auto-play Video Comments</div>
                <div class="text-xs text-gray-400 mt-1">Automatically play video comments when seeking</div>
              </div>
              <input
                type="checkbox"
                v-model="settings.autoPlayComments"
                class="w-5 h-5 rounded border-gray-600 bg-gray-700 text-blue-600 focus:ring-2 focus:ring-blue-500 focus:ring-offset-0"
              />
            </label>
          </div>
        </div>

        <!-- Tag Color Customization -->
        <div v-if="tags && tags.length > 0">
          <h3 class="text-lg font-semibold text-white mb-3 flex items-center gap-2">
            <svg class="w-5 h-5 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
            </svg>
            Custom Tag Colors
          </h3>

          <div class="space-y-2">
            <div
              v-for="tag in tags"
              :key="tag.id"
              class="flex items-center justify-between p-3 bg-gray-800 rounded-lg border border-gray-700"
            >
              <span class="text-white font-medium">{{ tag.name }}</span>
              <input
                type="color"
                :value="getTagColor(tag.id, tag.color)"
                @input="setTagColor(tag.id, $event.target.value)"
                class="w-10 h-10 rounded cursor-pointer border border-gray-600"
                :title="`Change color for ${tag.name}`"
              />
            </div>
          </div>
        </div>

        <!-- Keyboard Shortcuts -->
        <div>
          <h3 class="text-lg font-semibold text-white mb-3 flex items-center gap-2">
            <svg class="w-5 h-5 text-yellow-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4"/>
            </svg>
            Keyboard Shortcuts
          </h3>

          <div class="space-y-2 text-sm">
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Play/Pause</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">Space</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Seek Backward 5s</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">←</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Seek Forward 5s</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">→</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Seek Backward 10s</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">J</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Seek Forward 10s</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">L</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Pause</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">K</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Focus Comment Input</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">C</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Toggle Fullscreen</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">F</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Undo</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">Ctrl+Z</kbd>
            </div>
            <div class="flex items-center justify-between p-2 bg-gray-800 rounded">
              <span class="text-gray-400">Redo</span>
              <kbd class="px-2 py-1 bg-gray-700 text-white rounded border border-gray-600">Ctrl+Y</kbd>
            </div>
          </div>
        </div>

        <!-- UI Preferences -->
        <div>
          <h3 class="text-lg font-semibold text-white mb-3 flex items-center gap-2">
            <svg class="w-5 h-5 text-pink-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.343M11 7.343l1.657-1.657a2 2 0 012.828 0l2.829 2.829a2 2 0 010 2.828l-8.486 8.485M7 17h.01"/>
            </svg>
            UI Preferences
          </h3>

          <div class="space-y-3">
            <!-- Show Timestamps -->
            <label class="flex items-center justify-between cursor-pointer">
              <div>
                <div class="text-sm font-medium text-white">Show Timestamps</div>
                <div class="text-xs text-gray-400 mt-1">Display timestamps on comments</div>
              </div>
              <input
                type="checkbox"
                v-model="settings.showTimestamps"
                class="w-5 h-5 rounded border-gray-600 bg-gray-700 text-blue-600 focus:ring-2 focus:ring-blue-500 focus:ring-offset-0"
              />
            </label>

            <!-- Compact Mode -->
            <label class="flex items-center justify-between cursor-pointer">
              <div>
                <div class="text-sm font-medium text-white">Compact Mode</div>
                <div class="text-xs text-gray-400 mt-1">Reduce spacing and padding</div>
              </div>
              <input
                type="checkbox"
                v-model="settings.compactMode"
                class="w-5 h-5 rounded border-gray-600 bg-gray-700 text-blue-600 focus:ring-2 focus:ring-blue-500 focus:ring-offset-0"
              />
            </label>

            <!-- Enable Notifications -->
            <label class="flex items-center justify-between cursor-pointer">
              <div>
                <div class="text-sm font-medium text-white">Enable Notifications</div>
                <div class="text-xs text-gray-400 mt-1">Show activity notifications</div>
              </div>
              <input
                type="checkbox"
                v-model="settings.enableNotifications"
                class="w-5 h-5 rounded border-gray-600 bg-gray-700 text-blue-600 focus:ring-2 focus:ring-blue-500 focus:ring-offset-0"
              />
            </label>
          </div>
        </div>
      </div>

      <!-- Footer Actions -->
      <div class="p-6 border-t border-gray-800 space-y-2">
        <button
          @click="handleResetSettings"
          class="w-full px-4 py-3 bg-red-600 hover:bg-red-700 text-white rounded-lg font-medium transition-colors flex items-center justify-center gap-2"
        >
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/>
          </svg>
          Reset to Defaults
        </button>
        <button
          @click="$emit('close')"
          class="w-full px-4 py-3 bg-gray-800 hover:bg-gray-700 text-white rounded-lg font-medium transition-colors"
        >
          Close
        </button>
      </div>
    </div>
  </Transition>

  <!-- Backdrop -->
  <div
    v-if="show"
    class="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
    @click="$emit('close')"
  ></div>
</template>

<script setup>
import { useSettings } from '../../composables/useSettings'

const props = defineProps({
  show: {
    type: Boolean,
    default: false
  },
  tags: {
    type: Array,
    default: () => []
  }
})

defineEmits(['close'])

const { settings, resetSettings, setTagColor, getTagColor } = useSettings()

function handleResetSettings() {
  if (confirm('Are you sure you want to reset all settings to defaults? This cannot be undone.')) {
    resetSettings()
  }
}
</script>

<style scoped>
/* Custom scrollbar */
.overflow-y-auto::-webkit-scrollbar {
  width: 6px;
}

.overflow-y-auto::-webkit-scrollbar-track {
  background: #1f2937;
}

.overflow-y-auto::-webkit-scrollbar-thumb {
  background: #4b5563;
  border-radius: 3px;
}

.overflow-y-auto::-webkit-scrollbar-thumb:hover {
  background: #6b7280;
}
</style>
