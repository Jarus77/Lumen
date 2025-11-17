<template>
  <!-- Flask.do Style Share Modal -->
  <div class="modal-backdrop" @click.self="$emit('close')">
    <div class="modal-content max-w-lg w-full animate-fade-in-scale">
      <!-- Header -->
      <div class="mb-6">
        <div class="flex items-center justify-between mb-2">
          <h3 class="text-2xl font-bold text-white">Share this Flask</h3>
          <button
            @click="$emit('close')"
            class="p-2 hover:bg-dark-elevated rounded-lg text-gray-400 hover:text-white transition-colors"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>
        <p class="text-sm text-gray-400">
          Choose how others can access this Flask
        </p>
      </div>

      <!-- Share Link Section -->
      <div class="mb-6">
        <label class="block text-sm font-medium text-gray-300 mb-3">Share Link</label>
        <div class="flex items-center gap-2">
          <div class="flex-1 relative">
            <input
              ref="linkInput"
              :value="shareUrl"
              readonly
              class="w-full px-4 py-3 bg-dark-elevated text-white rounded-flask border border-dark-border text-sm font-mono pr-10 focus:border-flask-blue transition-colors"
            />
            <div class="absolute right-3 top-1/2 transform -translate-y-1/2">
              <svg class="w-4 h-4 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"/>
              </svg>
            </div>
          </div>
          <button
            @click="copyLink"
            class="px-5 py-3 flask-btn-primary hover-glow-blue relative overflow-hidden group"
          >
            <span class="flex items-center gap-2">
              <svg v-if="!copied" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"/>
              </svg>
              <svg v-else class="w-4 h-4 text-flask-green" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
              </svg>
              {{ copied ? 'Copied!' : 'Copy' }}
            </span>
          </button>
        </div>
      </div>

      <!-- Permission Cards -->
      <div class="mb-6">
        <label class="block text-sm font-medium text-gray-300 mb-3">Flask Permissions</label>
        <div class="space-y-3">
          <!-- Anyone can edit -->
          <div
            @click="selectedPermission = 'edit'"
            :class="[
              'flask-card cursor-pointer transition-all duration-200 group',
              selectedPermission === 'edit'
                ? 'ring-2 ring-flask-blue shadow-flask-glow-blue'
                : 'hover:border-gray-600'
            ]"
          >
            <div class="p-4">
              <div class="flex items-start justify-between mb-2">
                <div class="flex-1">
                  <div class="flex items-center gap-2 mb-1">
                    <svg class="w-5 h-5 text-flask-blue" fill="currentColor" viewBox="0 0 20 20">
                      <path d="M13.586 3.586a2 2 0 112.828 2.828l-.793.793-2.828-2.828.793-.793zM11.379 5.793L3 14.172V17h2.828l8.38-8.379-2.83-2.828z"/>
                    </svg>
                    <h4 class="text-base font-semibold text-white">Anyone with Link can edit</h4>
                  </div>
                  <p class="text-sm text-gray-400">
                    Anyone with the link can view and leave comments
                  </p>
                </div>
                <div
                  :class="[
                    'w-5 h-5 rounded-full border-2 flex items-center justify-center transition-all',
                    selectedPermission === 'edit'
                      ? 'border-flask-blue bg-flask-blue'
                      : 'border-gray-600'
                  ]"
                >
                  <svg v-if="selectedPermission === 'edit'" class="w-3 h-3 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
                  </svg>
                </div>
              </div>
            </div>
          </div>

          <!-- Anyone can view -->
          <div
            @click="selectedPermission = 'view'"
            :class="[
              'flask-card cursor-pointer transition-all duration-200 group',
              selectedPermission === 'view'
                ? 'ring-2 ring-flask-purple shadow-flask-glow-purple'
                : 'hover:border-gray-600'
            ]"
          >
            <div class="p-4">
              <div class="flex items-start justify-between mb-2">
                <div class="flex-1">
                  <div class="flex items-center gap-2 mb-1">
                    <svg class="w-5 h-5 text-flask-purple" fill="currentColor" viewBox="0 0 20 20">
                      <path d="M10 12a2 2 0 100-4 2 2 0 000 4z"/>
                      <path fill-rule="evenodd" d="M.458 10C1.732 5.943 5.522 3 10 3s8.268 2.943 9.542 7c-1.274 4.057-5.064 7-9.542 7S1.732 14.057.458 10zM14 10a4 4 0 11-8 0 4 4 0 018 0z" clip-rule="evenodd"/>
                    </svg>
                    <h4 class="text-base font-semibold text-white">Anyone with Link can view</h4>
                  </div>
                  <p class="text-sm text-gray-400">
                    View only - creator and editors can leave comments
                  </p>
                </div>
                <div
                  :class="[
                    'w-5 h-5 rounded-full border-2 flex items-center justify-center transition-all',
                    selectedPermission === 'view'
                      ? 'border-flask-purple bg-flask-purple'
                      : 'border-gray-600'
                  ]"
                >
                  <svg v-if="selectedPermission === 'view'" class="w-3 h-3 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
                  </svg>
                </div>
              </div>
            </div>
          </div>

          <!-- Secret / Private -->
          <div
            @click="selectedPermission = 'private'"
            :class="[
              'flask-card cursor-pointer transition-all duration-200 group',
              selectedPermission === 'private'
                ? 'ring-2 ring-flask-orange shadow-flask-glow-pink'
                : 'hover:border-gray-600'
            ]"
          >
            <div class="p-4">
              <div class="flex items-start justify-between mb-2">
                <div class="flex-1">
                  <div class="flex items-center gap-2 mb-1">
                    <svg class="w-5 h-5 text-flask-orange" fill="currentColor" viewBox="0 0 20 20">
                      <path fill-rule="evenodd" d="M5 9V7a5 5 0 0110 0v2a2 2 0 012 2v5a2 2 0 01-2 2H5a2 2 0 01-2-2v-5a2 2 0 012-2zm8-2v2H7V7a3 3 0 016 0z" clip-rule="evenodd"/>
                    </svg>
                    <h4 class="text-base font-semibold text-white">Private</h4>
                  </div>
                  <p class="text-sm text-gray-400">
                    Only you can view and edit this Flask
                  </p>
                </div>
                <div
                  :class="[
                    'w-5 h-5 rounded-full border-2 flex items-center justify-center transition-all',
                    selectedPermission === 'private'
                      ? 'border-flask-orange bg-flask-orange'
                      : 'border-gray-600'
                  ]"
                >
                  <svg v-if="selectedPermission === 'private'" class="w-3 h-3 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
                  </svg>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Info Banner -->
      <div class="p-4 bg-flask-blue/10 border border-flask-blue/30 rounded-flask-lg mb-6">
        <div class="flex items-start gap-3">
          <svg class="w-5 h-5 text-flask-blue flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/>
          </svg>
          <div>
            <p class="text-sm text-flask-blue font-semibold mb-1">Link Sharing</p>
            <p class="text-xs text-gray-300">
              This link will open the Flask on the current asset. Anyone with the link doesn't need to be part of your Flask team.
            </p>
          </div>
        </div>
      </div>

      <!-- Actions -->
      <div class="flex gap-3">
        <button
          @click="$emit('close')"
          class="flex-1 flask-btn-secondary"
        >
          Close
        </button>
        <button
          @click="savePermissions"
          :disabled="saving"
          class="flex-1 flask-btn-primary hover-glow-blue disabled:opacity-50"
        >
          <span class="flex items-center justify-center gap-2">
            <div v-if="saving" class="loading-spinner w-4 h-4"></div>
            {{ saving ? 'Saving...' : 'Save Changes' }}
          </span>
        </button>
      </div>
    </div>
  </div>

  <!-- Success Toast -->
  <Transition name="toast">
    <div
      v-if="showToast"
      class="fixed bottom-6 right-6 z-100 animate-slide-in-right"
    >
      <div class="flask-card px-6 py-4 flex items-center gap-3 shadow-flask-xl border-flask-green/30">
        <div class="w-10 h-10 bg-flask-green/20 rounded-full flex items-center justify-center">
          <svg class="w-5 h-5 text-flask-green" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
          </svg>
        </div>
        <div>
          <p class="text-sm font-semibold text-white">{{ toastMessage }}</p>
          <p class="text-xs text-gray-400">Ready to share!</p>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  shareUrl: {
    type: String,
    required: true
  },
  currentPermission: {
    type: String,
    default: 'edit' // 'edit', 'view', 'private'
  }
})

const emit = defineEmits(['close', 'save'])

// State
const linkInput = ref(null)
const copied = ref(false)
const selectedPermission = ref(props.currentPermission)
const saving = ref(false)
const showToast = ref(false)
const toastMessage = ref('')

// Methods
async function copyLink() {
  try {
    await navigator.clipboard.writeText(props.shareUrl)
    copied.value = true
    showToastNotification('Link copied to clipboard!')

    // Select the text in the input for visual feedback
    if (linkInput.value) {
      linkInput.value.select()
    }

    setTimeout(() => {
      copied.value = false
    }, 2000)
  } catch (error) {
    console.error('Failed to copy:', error)
    showToastNotification('Failed to copy link')
  }
}

async function savePermissions() {
  saving.value = true
  try {
    // Emit the save event with the selected permission
    emit('save', selectedPermission.value)

    showToastNotification('Permissions updated!')

    setTimeout(() => {
      emit('close')
    }, 1000)
  } catch (error) {
    console.error('Failed to save permissions:', error)
    showToastNotification('Failed to save permissions')
  } finally {
    saving.value = false
  }
}

function showToastNotification(message) {
  toastMessage.value = message
  showToast.value = true

  setTimeout(() => {
    showToast.value = false
  }, 3000)
}
</script>

<style scoped>
/* Toast Transitions */
.toast-enter-active,
.toast-leave-active {
  transition: all 0.3s ease;
}

.toast-enter-from {
  transform: translateX(100%);
  opacity: 0;
}

.toast-leave-to {
  transform: translateY(20px);
  opacity: 0;
}
</style>
