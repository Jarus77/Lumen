<template>
  <Transition name="toast-slide">
    <div
      v-if="visible"
      class="fixed z-[9999] max-w-md w-full shadow-2xl rounded-xl overflow-hidden"
      :class="positionClasses"
      role="alert"
      :aria-live="type === 'error' ? 'assertive' : 'polite'"
      :aria-atomic="true"
    >
      <div
        class="flex items-start gap-3 p-4 backdrop-blur-md"
        :class="typeClasses"
      >
        <!-- Icon -->
        <div class="flex-shrink-0">
          <!-- Success Icon -->
          <svg v-if="type === 'success'" class="w-6 h-6 text-green-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
          </svg>

          <!-- Error Icon -->
          <svg v-else-if="type === 'error'" class="w-6 h-6 text-red-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
          </svg>

          <!-- Warning Icon -->
          <svg v-else-if="type === 'warning'" class="w-6 h-6 text-yellow-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/>
          </svg>

          <!-- Info Icon -->
          <svg v-else-if="type === 'info'" class="w-6 h-6 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
          </svg>

          <!-- Loading Spinner -->
          <svg v-else-if="type === 'loading'" class="w-6 h-6 text-blue-400 animate-spin" fill="none" viewBox="0 0 24 24">
            <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
            <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
        </div>

        <!-- Content -->
        <div class="flex-1 min-w-0">
          <p v-if="title" class="font-semibold text-white mb-1">{{ title }}</p>
          <p class="text-sm text-gray-200">{{ message }}</p>
        </div>

        <!-- Close Button -->
        <button
          v-if="closeable"
          @click="close"
          class="flex-shrink-0 text-gray-400 hover:text-white transition-colors"
          aria-label="Close notification"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
          </svg>
        </button>
      </div>

      <!-- Progress Bar -->
      <div
        v-if="duration && !persistent"
        class="h-1 bg-gray-700/50"
      >
        <div
          class="h-full transition-all ease-linear"
          :class="progressBarClass"
          :style="{ width: `${progress}%` }"
        ></div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  type: {
    type: String,
    default: 'info',
    validator: (value) => ['success', 'error', 'warning', 'info', 'loading'].includes(value)
  },
  title: {
    type: String,
    default: ''
  },
  message: {
    type: String,
    required: true
  },
  duration: {
    type: Number,
    default: 5000 // 5 seconds
  },
  position: {
    type: String,
    default: 'bottom-right',
    validator: (value) => ['top-left', 'top-right', 'bottom-left', 'bottom-right', 'top-center', 'bottom-center'].includes(value)
  },
  persistent: {
    type: Boolean,
    default: false
  },
  closeable: {
    type: Boolean,
    default: true
  }
})

const emit = defineEmits(['close'])

const visible = ref(false)
const progress = ref(100)
let timer = null
let progressTimer = null

const positionClasses = computed(() => {
  const positions = {
    'top-left': 'top-6 left-6',
    'top-right': 'top-6 right-6',
    'bottom-left': 'bottom-6 left-6',
    'bottom-right': 'bottom-6 right-6',
    'top-center': 'top-6 left-1/2 -translate-x-1/2',
    'bottom-center': 'bottom-6 left-1/2 -translate-x-1/2'
  }
  return positions[props.position]
})

const typeClasses = computed(() => {
  const classes = {
    success: 'bg-gray-900/95 border border-green-600/30',
    error: 'bg-gray-900/95 border border-red-600/30',
    warning: 'bg-gray-900/95 border border-yellow-600/30',
    info: 'bg-gray-900/95 border border-blue-600/30',
    loading: 'bg-gray-900/95 border border-blue-600/30'
  }
  return classes[props.type]
})

const progressBarClass = computed(() => {
  const classes = {
    success: 'bg-green-600',
    error: 'bg-red-600',
    warning: 'bg-yellow-600',
    info: 'bg-blue-600',
    loading: 'bg-blue-600'
  }
  return classes[props.type]
})

function close() {
  visible.value = false
  if (timer) clearTimeout(timer)
  if (progressTimer) clearInterval(progressTimer)
  setTimeout(() => {
    emit('close')
  }, 300) // Wait for transition
}

function startTimer() {
  if (props.persistent || props.type === 'loading') return

  const interval = 50 // Update every 50ms
  const steps = props.duration / interval
  let currentStep = 0

  progressTimer = setInterval(() => {
    currentStep++
    progress.value = 100 - (currentStep / steps) * 100

    if (currentStep >= steps) {
      clearInterval(progressTimer)
    }
  }, interval)

  timer = setTimeout(() => {
    close()
  }, props.duration)
}

onMounted(() => {
  visible.value = true
  startTimer()
})

onUnmounted(() => {
  if (timer) clearTimeout(timer)
  if (progressTimer) clearInterval(progressTimer)
})
</script>

<style scoped>
/* Toast slide-in animation */
.toast-slide-enter-active {
  transition: all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

.toast-slide-leave-active {
  transition: all 0.2s ease-in;
}

/* Position-specific animations */
.toast-slide-enter-from.top-6,
.toast-slide-enter-from.top-center {
  opacity: 0;
  transform: translateY(-100px);
}

.toast-slide-enter-from.bottom-6,
.toast-slide-enter-from.bottom-center {
  opacity: 0;
  transform: translateY(100px);
}

.toast-slide-enter-from.left-6 {
  opacity: 0;
  transform: translateX(-100px);
}

.toast-slide-enter-from.right-6 {
  opacity: 0;
  transform: translateX(100px);
}

.toast-slide-leave-to {
  opacity: 0;
  transform: scale(0.9);
}
</style>
