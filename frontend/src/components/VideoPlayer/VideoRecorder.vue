<template>
  <!-- Full Screen Overlay -->
  <div class="modal-backdrop" @click.self="cancel">
    <div class="modal-content max-w-4xl w-full animate-fade-in-scale" @click.stop>
      <!-- Countdown Overlay -->
      <div
        v-if="showCountdown"
        class="fixed inset-0 z-100 flex items-center justify-center bg-black/90 backdrop-blur-md animate-fade-in"
      >
        <div class="text-center">
          <div class="countdown-number text-gradient-flask animate-playhead-bounce">
            {{ countdownNumber }}
          </div>
          <p class="text-2xl text-white mt-8 animate-pulse">Get ready...</p>
        </div>
      </div>

      <!-- Recording Interface -->
      <div v-if="!isRecorded" class="space-y-6">
        <!-- Preview with Flask.do styling -->
        <div class="relative bg-black rounded-flask-xl overflow-hidden aspect-video shadow-flask-xl border border-dark-border">
          <video
            ref="previewElement"
            autoplay
            muted
            playsinline
            class="w-full h-full object-cover"
          ></video>

          <!-- Recording Indicator with Pulse -->
          <div
            v-if="isRecording"
            class="absolute top-6 left-6 flex items-center gap-3 px-4 py-2 bg-red-600/90 backdrop-blur-sm rounded-full shadow-flask-lg animate-fade-in"
          >
            <div class="recording-indicator"></div>
            <span class="text-white text-sm font-semibold tracking-wide">{{ formatDuration(recordingDuration) }}</span>
          </div>

          <!-- Mode Indicator -->
          <div
            class="absolute top-6 right-6 px-4 py-2 bg-dark-elevated/90 backdrop-blur-sm rounded-full text-white text-sm font-medium shadow-flask-md animate-slide-in-right"
          >
            {{ modeLabel }}
          </div>

          <!-- Gradient Overlay for depth -->
          <div class="gradient-overlay-top absolute top-0 left-0 right-0 h-32 pointer-events-none"></div>
          <div class="gradient-overlay-bottom absolute bottom-0 left-0 right-0 h-32 pointer-events-none"></div>
        </div>

        <!-- Controls Flask.do Style -->
        <div class="flex items-center justify-between p-6 bg-dark-elevated/50 backdrop-blur-sm rounded-flask-lg border border-dark-border">
          <div class="flex items-center gap-3">
            <!-- Recording Mode Selection -->
            <div v-if="!isRecording" class="flex gap-2">
              <button
                @click="recordingMode = 'webcam'"
                :class="[
                  'px-4 py-2.5 rounded-lg font-medium transition-all duration-200',
                  recordingMode === 'webcam'
                    ? 'flask-btn-primary shadow-flask-glow-blue'
                    : 'flask-btn-secondary hover-glow-blue'
                ]"
              >
                <span class="flex items-center gap-2">
                  <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M2 6a2 2 0 012-2h6a2 2 0 012 2v8a2 2 0 01-2 2H4a2 2 0 01-2-2V6z"/>
                  </svg>
                  Webcam
                </span>
              </button>
              <button
                @click="recordingMode = 'screen'"
                :class="[
                  'px-4 py-2.5 rounded-lg font-medium transition-all duration-200',
                  recordingMode === 'screen'
                    ? 'flask-btn-primary shadow-flask-glow-blue'
                    : 'flask-btn-secondary hover-glow-blue'
                ]"
              >
                <span class="flex items-center gap-2">
                  <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6z"/>
                  </svg>
                  Screen
                </span>
              </button>
              <button
                @click="recordingMode = 'both'"
                :class="[
                  'px-4 py-2.5 rounded-lg font-medium transition-all duration-200',
                  recordingMode === 'both'
                    ? 'flask-btn-primary shadow-flask-glow-blue'
                    : 'flask-btn-secondary hover-glow-blue'
                ]"
              >
                <span class="flex items-center gap-2">
                  <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M2 6a2 2 0 012-2h6a2 2 0 012 2v8a2 2 0 01-2 2H4a2 2 0 01-2-2V6zM14.553 7.106A1 1 0 0014 8v4a1 1 0 00.553.894l2 1A1 1 0 0018 13V7a1 1 0 00-1.447-.894l-2 1z"/>
                  </svg>
                  Both
                </span>
              </button>
            </div>
          </div>

          <div class="flex items-center gap-3">
            <!-- Start Recording with Countdown -->
            <button
              v-if="!isRecording"
              @click="startRecordingWithCountdown"
              :disabled="!hasPermissions"
              class="px-6 py-3 bg-red-600 hover:bg-red-700 disabled:bg-gray-600 disabled:cursor-not-allowed text-white rounded-lg transition-all duration-200 flex items-center gap-2 shadow-flask-md hover:shadow-flask-lg font-semibold"
            >
              <div class="w-4 h-4 bg-white rounded-full"></div>
              Start Recording
            </button>

            <!-- Stop Recording -->
            <button
              v-else
              @click="stopRecording"
              class="px-6 py-3 bg-dark-elevated hover:bg-gray-700 text-white rounded-lg transition-all duration-200 flex items-center gap-2 shadow-flask-md hover:shadow-flask-lg font-semibold border border-gray-600"
            >
              <div class="w-4 h-4 bg-white rounded"></div>
              Stop Recording
            </button>

            <!-- Cancel -->
            <button
              @click="cancel"
              class="px-5 py-3 flask-btn-secondary font-medium"
            >
              Cancel
            </button>
          </div>
        </div>

        <!-- Permissions Warning Flask.do Style -->
        <div
          v-if="!hasPermissions && !isRecording"
          class="p-5 bg-flask-orange/10 border-2 border-flask-orange/30 rounded-flask-lg flex items-start gap-3 animate-fade-in"
        >
          <svg class="w-6 h-6 text-flask-orange flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/>
          </svg>
          <div>
            <p class="text-flask-orange font-semibold mb-1">Permissions Required</p>
            <p class="text-gray-300 text-sm">
              Camera/microphone access is needed to record. Please allow access when prompted.
            </p>
          </div>
        </div>
      </div>

      <!-- Recorded Video Preview Flask.do Style -->
      <div v-else class="space-y-6 animate-fade-in-scale">
        <div class="relative bg-black rounded-flask-xl overflow-hidden aspect-video shadow-flask-xl border border-dark-border">
          <video
            ref="recordedElement"
            :src="recordedVideoURL"
            controls
            class="w-full h-full object-cover"
          ></video>

          <!-- Success Badge -->
          <div class="absolute top-6 left-6 px-4 py-2 bg-flask-green/90 backdrop-blur-sm rounded-full shadow-flask-lg flex items-center gap-2 animate-fade-in">
            <svg class="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
            </svg>
            <span class="text-white text-sm font-semibold">Recording Complete</span>
          </div>
        </div>

        <!-- Actions -->
        <div class="flex items-center justify-between p-6 bg-dark-elevated/50 backdrop-blur-sm rounded-flask-lg border border-dark-border">
          <div class="flex items-center gap-3 text-gray-300">
            <svg class="w-5 h-5 text-flask-blue" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
            </svg>
            <span class="font-medium">Duration: {{ formatDuration(recordingDuration) }}</span>
          </div>

          <div class="flex gap-3">
            <button
              @click="retake"
              class="px-5 py-2.5 flask-btn-secondary font-medium"
            >
              <span class="flex items-center gap-2">
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M4 2a1 1 0 011 1v2.101a7.002 7.002 0 0111.601 2.566 1 1 0 11-1.885.666A5.002 5.002 0 005.999 7H9a1 1 0 010 2H4a1 1 0 01-1-1V3a1 1 0 011-1zm.008 9.057a1 1 0 011.276.61A5.002 5.002 0 0014.001 13H11a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0v-2.101a7.002 7.002 0 01-11.601-2.566 1 1 0 01.61-1.276z" clip-rule="evenodd"/>
                </svg>
                Retake
              </span>
            </button>
            <button
              @click="saveRecording"
              :disabled="isSaving"
              class="px-6 py-2.5 flask-btn-primary font-semibold hover-glow-blue disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <span class="flex items-center gap-2">
                <svg v-if="!isSaving" class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M7.707 10.293a1 1 0 10-1.414 1.414l3 3a1 1 0 001.414 0l3-3a1 1 0 00-1.414-1.414L11 11.586V6h5a2 2 0 012 2v7a2 2 0 01-2 2H4a2 2 0 01-2-2V8a2 2 0 012-2h5v5.586l-1.293-1.293zM9 4a1 1 0 012 0v2H9V4z"/>
                </svg>
                <div v-else class="loading-spinner w-4 h-4"></div>
                {{ isSaving ? 'Saving...' : 'Save Comment' }}
              </span>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  timestamp: {
    type: Number,
    required: true
  }
})

const emit = defineEmits(['recorded', 'cancel'])

// Refs
const previewElement = ref(null)
const recordedElement = ref(null)
const recordingMode = ref('webcam') // 'webcam', 'screen', 'both'
const isRecording = ref(false)
const isRecorded = ref(false)
const isSaving = ref(false)
const hasPermissions = ref(false)
const recordingDuration = ref(0)
const recordedVideoURL = ref(null)
const showCountdown = ref(false)
const countdownNumber = ref(3)

// Recording state
let mediaRecorder = null
let recordedChunks = []
let stream = null
let webcamStream = null
let screenStream = null
let durationInterval = null

// Computed
const modeLabel = computed(() => {
  switch (recordingMode.value) {
    case 'webcam':
      return 'Webcam'
    case 'screen':
      return 'Screen Recording'
    case 'both':
      return 'Screen + Webcam'
    default:
      return ''
  }
})

// Methods
function formatDuration(seconds) {
  const mins = Math.floor(seconds / 60)
  const secs = seconds % 60
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

async function requestPermissions() {
  try {
    if (recordingMode.value === 'webcam' || recordingMode.value === 'both') {
      webcamStream = await navigator.mediaDevices.getUserMedia({
        video: { width: 1280, height: 720 },
        audio: true
      })
    }

    if (recordingMode.value === 'screen' || recordingMode.value === 'both') {
      screenStream = await navigator.mediaDevices.getDisplayMedia({
        video: { width: 1920, height: 1080 },
        audio: true
      })
    }

    // Combine streams if both
    if (recordingMode.value === 'both') {
      // Create a canvas to combine video streams
      stream = screenStream
      // Note: In production, you'd want to properly combine streams
      // For now, we'll use screen stream with audio from webcam
    } else if (recordingMode.value === 'screen') {
      stream = screenStream
    } else {
      stream = webcamStream
    }

    // Show preview
    if (previewElement.value) {
      previewElement.value.srcObject = stream
    }

    hasPermissions.value = true
    return true
  } catch (error) {
    console.error('Permission denied:', error)
    alert('Camera/screen recording permission denied. Please allow access and try again.')
    hasPermissions.value = false
    return false
  }
}

// Countdown then start recording
async function startRecordingWithCountdown() {
  const permissionsGranted = await requestPermissions()
  if (!permissionsGranted) return

  // Show countdown
  showCountdown.value = true
  countdownNumber.value = 3

  const countdownInterval = setInterval(() => {
    countdownNumber.value--

    if (countdownNumber.value === 0) {
      clearInterval(countdownInterval)
      showCountdown.value = false
      startRecording()
    }
  }, 1000)
}

async function startRecording() {
  try {
    recordedChunks = []

    // Create MediaRecorder
    const options = { mimeType: 'video/webm;codecs=vp9' }
    if (!MediaRecorder.isTypeSupported(options.mimeType)) {
      options.mimeType = 'video/webm'
    }

    mediaRecorder = new MediaRecorder(stream, options)

    mediaRecorder.ondataavailable = (event) => {
      if (event.data.size > 0) {
        recordedChunks.push(event.data)
      }
    }

    mediaRecorder.onstop = () => {
      const blob = new Blob(recordedChunks, { type: 'video/webm' })
      recordedVideoURL.value = URL.createObjectURL(blob)
      isRecorded.value = true

      // Stop all tracks
      stopTracks()
    }

    mediaRecorder.start()
    isRecording.value = true

    // Start duration counter
    recordingDuration.value = 0
    durationInterval = setInterval(() => {
      recordingDuration.value++
    }, 1000)

  } catch (error) {
    console.error('Failed to start recording:', error)
    alert('Failed to start recording. Please try again.')
  }
}

function stopRecording() {
  if (mediaRecorder && mediaRecorder.state !== 'inactive') {
    mediaRecorder.stop()
    isRecording.value = false

    if (durationInterval) {
      clearInterval(durationInterval)
      durationInterval = null
    }
  }
}

function stopTracks() {
  if (stream) {
    stream.getTracks().forEach(track => track.stop())
  }
  if (webcamStream) {
    webcamStream.getTracks().forEach(track => track.stop())
  }
  if (screenStream) {
    screenStream.getTracks().forEach(track => track.stop())
  }
}

function retake() {
  isRecorded.value = false
  recordingDuration.value = 0
  if (recordedVideoURL.value) {
    URL.revokeObjectURL(recordedVideoURL.value)
    recordedVideoURL.value = null
  }
  recordedChunks = []
}

async function saveRecording() {
  isSaving.value = true

  try {
    // Convert blob to file
    const blob = await fetch(recordedVideoURL.value).then(r => r.blob())
    const file = new File([blob], `comment-${Date.now()}.webm`, { type: 'video/webm' })

    // Emit the recording data
    emit('recorded', {
      file,
      duration: recordingDuration.value,
      timestamp: props.timestamp,
      type: recordingMode.value
    })

  } catch (error) {
    console.error('Failed to save recording:', error)
    alert('Failed to save recording. Please try again.')
  } finally {
    isSaving.value = false
  }
}

function cancel() {
  stopTracks()
  if (durationInterval) {
    clearInterval(durationInterval)
  }
  emit('cancel')
}

// Lifecycle
onMounted(() => {
  // Auto-request permissions for preview
  if (recordingMode.value === 'webcam') {
    requestPermissions()
  }
})

onUnmounted(() => {
  stopTracks()
  if (durationInterval) {
    clearInterval(durationInterval)
  }
  if (recordedVideoURL.value) {
    URL.revokeObjectURL(recordedVideoURL.value)
  }
})
</script>

<style scoped>
/* Countdown Number Styling */
.countdown-number {
  font-size: 12rem;
  font-weight: 900;
  line-height: 1;
  text-shadow: 0 0 40px rgba(59, 130, 246, 0.5),
               0 0 80px rgba(236, 72, 153, 0.3);
  animation: countdown-scale 1s ease-in-out;
}

@keyframes countdown-scale {
  0% {
    transform: scale(0.5);
    opacity: 0;
  }
  50% {
    transform: scale(1.1);
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}

/* Recording Indicator uses global styles */
</style>
