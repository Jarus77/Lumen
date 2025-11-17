<template>
  <div class="video-player-container w-full h-full">
    <!-- Video Player -->
    <div class="relative bg-black rounded-lg overflow-hidden shadow-2xl border border-gray-800 w-full h-full flex items-center justify-center">
      <!-- YouTube Player -->
      <div v-if="sourceType === 'youtube'" class="w-full h-full flex items-center justify-center">
        <div class="aspect-video w-full max-h-full">
          <iframe
            ref="youtubePlayer"
            :src="youtubeEmbedUrl"
            class="w-full h-full"
            frameborder="0"
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
            allowfullscreen
          ></iframe>
        </div>
      </div>

      <!-- HTML5 Video Player -->
      <div v-else class="w-full h-full bg-gray-900 flex items-center justify-center">
        <video
          v-if="videoUrl"
          ref="videoElement"
          class="max-w-full max-h-full object-contain"
          :src="videoUrl"
          @timeupdate="handleTimeUpdate"
          @loadedmetadata="handleLoadedMetadata"
          @play="isPlaying = true"
          @pause="isPlaying = false"
          @error="handleVideoError"
          preload="metadata"
          controls
          playsinline
        ></video>
        <div v-else class="text-gray-500">
          <p>No video available</p>
        </div>
      </div>
      <!-- Gradient Comment Markers Overlay (Flask.do Style) -->
      <div
        v-if="showMarkers && comments.length > 0"
        class="absolute bottom-16 left-0 right-0 h-2 pointer-events-none z-20"
      >
        <div
          v-for="(comment, index) in comments"
          :key="comment.id"
          :style="{ left: `${(comment.timestamp / duration) * 100}%` }"
          class="absolute top-0 w-1 h-full rounded-full animate-marker-appear"
          :class="getMarkerGradientClass(index)"
          :title="`Comment at ${formatTime(comment.timestamp)}`"
        ></div>
      </div>
    </div>

    <!-- Custom Controls -->
    <div class="mt-4 space-y-2">
      <!-- Timeline / Progress Bar (Flask.do Style) -->
      <div class="relative">
        <!-- Progress Bar -->
        <div
          ref="timelineElement"
          class="h-2 bg-dark-elevated rounded-flask cursor-pointer hover:h-3 transition-all duration-200 group border border-dark-border"
          @click="handleTimelineClick"
          @mouseenter="showTimelineTooltip = true"
          @mouseleave="showTimelineTooltip = false"
          @mousemove="handleTimelineHover"
        >
          <!-- Loaded/Buffered -->
          <div
            class="h-full bg-dark-hover rounded-flask transition-all"
            :style="{ width: `${bufferedPercent}%` }"
          ></div>

          <!-- Current Progress (Gradient) -->
          <div
            class="absolute top-0 h-full rounded-flask bg-gradient-flask transition-all"
            :style="{ width: `${progressPercent}%` }"
          ></div>

          <!-- Gradient Comment Markers on Timeline -->
          <div
            v-for="(comment, index) in comments"
            :key="`marker-${comment.id}`"
            :style="{ left: `${(comment.timestamp / duration) * 100}%` }"
            class="absolute top-0 w-1 h-full rounded-full cursor-pointer transition-all duration-200 hover:scale-y-150 hover:w-1.5 animate-marker-appear"
            :class="getMarkerGradientClass(index)"
            :title="comment.text || 'Comment'"
            @click.stop="seekTo(comment.timestamp)"
          ></div>

          <!-- Playhead (Animated) -->
          <div
            class="absolute top-1/2 -translate-y-1/2 w-4 h-4 bg-white rounded-full shadow-flask-lg transition-all duration-150 group-hover:w-5 group-hover:h-5 animate-playhead-bounce"
            :style="{ left: `${progressPercent}%`, marginLeft: '-8px' }"
          >
            <div class="absolute inset-0 rounded-full bg-gradient-flask opacity-30"></div>
          </div>
        </div>

        <!-- Timeline Tooltip (Flask.do Style) -->
        <div
          v-if="showTimelineTooltip"
          class="absolute -top-10 bg-dark-elevated text-white text-xs px-3 py-2 rounded-flask pointer-events-none border border-dark-border shadow-flask-lg animate-fade-in"
          :style="{ left: `${tooltipPercent}%`, transform: 'translateX(-50%)' }"
        >
          <span class="font-medium">{{ formatTime(tooltipTime) }}</span>
          <div class="absolute bottom-0 left-1/2 -translate-x-1/2 translate-y-full w-0 h-0 border-l-4 border-r-4 border-t-4 border-transparent border-t-dark-elevated"></div>
        </div>
      </div>

      <!-- Playback Controls (Flask.do Style) -->
      <div class="flex items-center justify-between px-2">
        <div class="flex items-center gap-3">
          <!-- Play/Pause -->
          <button
            @click="togglePlayPause"
            class="w-11 h-11 flex items-center justify-center bg-gradient-flask hover-glow-blue rounded-full transition-all duration-200 shadow-flask-md hover:scale-105"
          >
            <svg v-if="!isPlaying" class="w-5 h-5 text-white ml-0.5" fill="currentColor" viewBox="0 0 20 20">
              <path d="M6.3 2.841A1.5 1.5 0 004 4.11V15.89a1.5 1.5 0 002.3 1.269l9.344-5.89a1.5 1.5 0 000-2.538L6.3 2.84z"/>
            </svg>
            <svg v-else class="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
              <path d="M5.75 3a.75.75 0 00-.75.75v12.5c0 .414.336.75.75.75h1.5a.75.75 0 00.75-.75V3.75A.75.75 0 007.25 3h-1.5zM12.75 3a.75.75 0 00-.75.75v12.5c0 .414.336.75.75.75h1.5a.75.75 0 00.75-.75V3.75a.75.75 0 00-.75-.75h-1.5z"/>
            </svg>
          </button>

          <!-- Skip Backward -->
          <button
            @click="skipBackward"
            class="w-9 h-9 flex items-center justify-center hover:bg-dark-elevated rounded-flask transition-all duration-200 hover:scale-110 text-gray-400 hover:text-white"
            title="Skip 5s backward"
          >
            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path d="M8.445 14.832A1 1 0 0010 14v-2.798l5.445 3.63A1 1 0 0017 14V6a1 1 0 00-1.555-.832L10 8.798V6a1 1 0 00-1.555-.832l-6 4a1 1 0 000 1.664l6 4z"/>
            </svg>
          </button>

          <!-- Skip Forward -->
          <button
            @click="skipForward"
            class="w-9 h-9 flex items-center justify-center hover:bg-dark-elevated rounded-flask transition-all duration-200 hover:scale-110 text-gray-400 hover:text-white"
            title="Skip 5s forward"
          >
            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path d="M4.555 5.168A1 1 0 003 6v8a1 1 0 001.555.832L10 11.202V14a1 1 0 001.555.832l6-4a1 1 0 000-1.664l-6-4A1 1 0 0010 6v2.798l-5.445-3.63z"/>
            </svg>
          </button>

          <!-- Time Display -->
          <div class="text-sm font-medium text-gray-300 bg-dark-elevated px-3 py-1.5 rounded-flask border border-dark-border">
            <span class="text-white">{{ formatTime(currentTime) }}</span>
            <span class="text-gray-500 mx-1">/</span>
            <span class="text-gray-400">{{ formatTime(duration) }}</span>
          </div>
        </div>

        <div class="flex items-center gap-2">
          <!-- Playback Speed -->
          <select
            v-model="playbackRate"
            @change="changePlaybackRate"
            class="text-sm bg-dark-elevated hover:bg-dark-hover text-white px-3 py-1.5 rounded-flask cursor-pointer border border-dark-border transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-flask-blue"
          >
            <option value="0.5">0.5×</option>
            <option value="0.75">0.75×</option>
            <option value="1">1×</option>
            <option value="1.25">1.25×</option>
            <option value="1.5">1.5×</option>
            <option value="2">2×</option>
          </select>

          <!-- Volume -->
          <button
            @click="toggleMute"
            class="w-9 h-9 flex items-center justify-center hover:bg-dark-elevated rounded-flask transition-all duration-200 hover:scale-110 text-gray-400 hover:text-white"
            :title="isMuted ? 'Unmute' : 'Mute'"
          >
            <svg v-if="!isMuted" class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z"/>
            </svg>
            <svg v-else class="w-5 h-5 text-flask-orange" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M9.383 3.076A1 1 0 0110 4v12a1 1 0 01-1.707.707L4.586 13H2a1 1 0 01-1-1V8a1 1 0 011-1h2.586l3.707-3.707a1 1 0 011.09-.217zM12.293 7.293a1 1 0 011.414 0L15 8.586l1.293-1.293a1 1 0 111.414 1.414L16.414 10l1.293 1.293a1 1 0 01-1.414 1.414L15 11.414l-1.293 1.293a1 1 0 01-1.414-1.414L13.586 10l-1.293-1.293a1 1 0 010-1.414z" clip-rule="evenodd"/>
            </svg>
          </button>

          <!-- Fullscreen -->
          <button
            @click="toggleFullscreen"
            class="w-9 h-9 flex items-center justify-center hover:bg-dark-elevated rounded-flask transition-all duration-200 hover:scale-110 text-gray-400 hover:text-white"
            title="Fullscreen"
          >
            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M3 4a1 1 0 011-1h4a1 1 0 010 2H6.414l2.293 2.293a1 1 0 11-1.414 1.414L5 6.414V8a1 1 0 01-2 0V4zm9 1a1 1 0 010-2h4a1 1 0 011 1v4a1 1 0 01-2 0V6.414l-2.293 2.293a1 1 0 11-1.414-1.414L13.586 5H12zm-9 7a1 1 0 012 0v1.586l2.293-2.293a1 1 0 111.414 1.414L6.414 15H8a1 1 0 010 2H4a1 1 0 01-1-1v-4zm13-1a1 1 0 011 1v4a1 1 0 01-1 1h-4a1 1 0 010-2h1.586l-2.293-2.293a1 1 0 111.414-1.414L15 13.586V12a1 1 0 011-1z" clip-rule="evenodd"/>
            </svg>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  videoUrl: {
    type: String,
    required: true
  },
  sourceType: {
    type: String,
    default: 'youtube' // 'youtube' or 'upload'
  },
  comments: {
    type: Array,
    default: () => []
  },
  showMarkers: {
    type: Boolean,
    default: true
  }
})

const emit = defineEmits(['timeUpdate', 'durationChange', 'seeked'])

// Refs
const videoElement = ref(null)
const youtubePlayer = ref(null)
const timelineElement = ref(null)
const currentTime = ref(0)
const duration = ref(0)
const bufferedPercent = ref(0)
const isPlaying = ref(false)
const isMuted = ref(false)
const playbackRate = ref(1)
const showTimelineTooltip = ref(false)
const tooltipTime = ref(0)
const tooltipPercent = ref(0)

// Computed
const progressPercent = computed(() => {
  return duration.value > 0 ? (currentTime.value / duration.value) * 100 : 0
})

const youtubeEmbedUrl = computed(() => {
  if (!props.videoUrl) return ''
  const videoId = extractYouTubeID(props.videoUrl)
  return `https://www.youtube.com/embed/${videoId}?enablejsapi=1`
})

// Polling for YouTube player time
let timePollingInterval = null

// Methods
function extractYouTubeID(url) {
  const regExp = /^.*(youtu.be\/|v\/|u\/\w\/|embed\/|watch\?v=|&v=)([^#&?]*).*/
  const match = url.match(regExp)
  return match && match[2].length === 11 ? match[2] : null
}

function startTimePolling() {
  // For YouTube, we need to poll for time since iframe doesn't emit events
  if (props.sourceType === 'youtube') {
    timePollingInterval = setInterval(() => {
      // Simulate time progression for YouTube
      // In a real app, you'd use YouTube IFrame API
      currentTime.value += 0.5
      emit('timeUpdate', currentTime.value)
    }, 500)
  }
}

function stopTimePolling() {
  if (timePollingInterval) {
    clearInterval(timePollingInterval)
    timePollingInterval = null
  }
}

function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function handleTimeUpdate(event) {
  currentTime.value = event.target.currentTime
  emit('timeUpdate', currentTime.value)
}

function handleLoadedMetadata(event) {
  duration.value = event.target.duration
  emit('durationChange', duration.value)
  emit('ready')
}

function handleVideoError(event) {
  const error = event.target.error
  console.error('❌ Video loading error:', {
    code: error?.code,
    message: error?.message,
    videoSrc: event.target.src,
    networkState: event.target.networkState,
    readyState: event.target.readyState
  })

  // Error code meanings:
  // 1 = MEDIA_ERR_ABORTED
  // 2 = MEDIA_ERR_NETWORK
  // 3 = MEDIA_ERR_DECODE
  // 4 = MEDIA_ERR_SRC_NOT_SUPPORTED

  switch(error?.code) {
    case 1:
      console.error('Error: Video loading aborted by user')
      break
    case 2:
      console.error('Error: Network error while loading video')
      break
    case 3:
      console.error('Error: Video decoding failed')
      break
    case 4:
      console.error('Error: Video format not supported or source not found')
      break
    default:
      console.error('Error: Unknown video error')
  }

  // Optionally emit error event
  emit('error', error)
}

function togglePlayPause() {
  // For YouTube, just toggle the playing state
  // In production, you'd use YouTube IFrame API to control playback
  if (props.sourceType === 'youtube') {
    isPlaying.value = !isPlaying.value
    return
  }

  // For HTML5 video
  if (!videoElement.value) return

  if (isPlaying.value) {
    videoElement.value.pause()
  } else {
    videoElement.value.play()
  }
}

function skipBackward() {
  seekTo(Math.max(0, currentTime.value - 5))
}

function skipForward() {
  seekTo(Math.min(duration.value, currentTime.value + 5))
}

function seekTo(time) {
  // For YouTube, just update the current time
  // In production, you'd use YouTube IFrame API to seek
  if (props.sourceType === 'youtube') {
    currentTime.value = time
    emit('seeked', time)
    return
  }

  // For HTML5 video
  if (!videoElement.value) return
  videoElement.value.currentTime = time
  currentTime.value = time
  emit('seeked', time)
}

function handleTimelineClick(event) {
  const rect = timelineElement.value.getBoundingClientRect()
  const percent = (event.clientX - rect.left) / rect.width
  const time = percent * duration.value
  seekTo(time)
}

function handleTimelineHover(event) {
  const rect = timelineElement.value.getBoundingClientRect()
  const percent = (event.clientX - rect.left) / rect.width
  tooltipPercent.value = percent * 100
  tooltipTime.value = percent * duration.value
}

function changePlaybackRate() {
  if (!videoElement.value) return
  videoElement.value.playbackRate = parseFloat(playbackRate.value)
}

function toggleMute() {
  if (!videoElement.value) return
  videoElement.value.muted = !videoElement.value.muted
  isMuted.value = videoElement.value.muted
}

function toggleFullscreen() {
  const container = videoElement.value?.parentElement
  if (!container) return

  if (!document.fullscreenElement) {
    container.requestFullscreen()
  } else {
    document.exitFullscreen()
  }
}

// Keyboard shortcuts
function handleKeyPress(event) {
  // Don't trigger shortcuts if user is typing in an input/textarea
  const activeElement = document.activeElement
  const isTyping = activeElement && (
    activeElement.tagName === 'INPUT' ||
    activeElement.tagName === 'TEXTAREA' ||
    activeElement.isContentEditable
  )

  if (isTyping) return
  if (!videoElement.value) return

  switch (event.key) {
    case ' ':
      event.preventDefault()
      togglePlayPause()
      break
    case 'ArrowLeft':
      event.preventDefault()
      skipBackward()
      break
    case 'ArrowRight':
      event.preventDefault()
      skipForward()
      break
    case 'f':
      toggleFullscreen()
      break
    case 'm':
      toggleMute()
      break
  }
}

// Lifecycle
onMounted(() => {
  console.log('🎬 VideoPlayer mounted with props:', {
    videoUrl: props.videoUrl,
    sourceType: props.sourceType,
    comments: props.comments?.length
  })

  window.addEventListener('keydown', handleKeyPress)

  // For YouTube videos, set a default duration and start time polling
  if (props.sourceType === 'youtube') {
    // Set a reasonable default duration (YouTube videos don't emit metadata events)
    // In production, you'd use YouTube IFrame API to get actual duration
    duration.value = 600 // 10 minutes default
  }
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeyPress)
  stopTimePolling()
})

// Watch for source type changes to handle YouTube polling
watch(() => props.sourceType, (newType) => {
  if (newType === 'youtube') {
    duration.value = 600 // 10 minutes default
  } else {
    stopTimePolling()
  }
})

// Watch for play state changes to control polling
watch(isPlaying, (playing) => {
  if (props.sourceType === 'youtube') {
    if (playing) {
      startTimePolling()
    } else {
      stopTimePolling()
    }
  }
})

// Get gradient class for markers (cycling through gradients)
function getMarkerGradientClass(index) {
  const gradients = [
    'bg-gradient-blue-purple',
    'bg-gradient-pink-orange',
    'bg-gradient-green-teal',
    'bg-gradient-purple-pink',
    'bg-gradient-orange-red',
    'bg-gradient-teal-blue',
    'bg-gradient-flask'
  ]
  return gradients[index % gradients.length]
}

// Expose methods for parent component
defineExpose({
  seekTo,
  togglePlayPause,
  getCurrentTime: () => currentTime.value,
  getDuration: () => duration.value
})
</script>

<style scoped>
.video-player-container {
  @apply text-white;
}

select {
  @apply focus:outline-none focus:ring-2 focus:ring-blue-500;
}
</style>
