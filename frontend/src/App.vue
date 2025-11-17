<!-- App.vue - Main Vue Application -->
<template>
  <div id="app" class="min-h-screen bg-gray-50">
    <!-- Navigation Header -->
    <nav v-if="authStore.isAuthenticated" class="bg-white shadow-sm border-b sticky top-0 z-40">
      <div class="max-w-7xl mx-auto px-4 py-3 flex justify-between items-center">
        <!-- Logo -->
        <router-link to="/" class="flex items-center gap-2 hover:opacity-80 transition">
          <div class="w-9 h-9 bg-gradient-to-br from-blue-600 to-blue-700 rounded-xl flex items-center justify-center shadow-lg">
            <span class="text-white font-bold text-lg">F</span>
          </div>
          <h1 class="text-xl font-bold text-gray-900">Flask</h1>
        </router-link>

        <!-- Right Side -->
        <div class="flex items-center gap-3">
          <router-link
            to="/"
            class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-lg hover:bg-gray-100 transition"
          >
            Dashboard
          </router-link>

          <button
            @click="showNewFlaskModal = true"
            class="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition flex items-center gap-2 shadow-sm"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
            </svg>
            New Flask
          </button>

          <!-- User Menu -->
          <div class="relative">
            <button
              @click="showUserMenu = !showUserMenu"
              class="flex items-center gap-2 px-3 py-2 rounded-lg hover:bg-gray-100 transition"
            >
              <div class="w-8 h-8 bg-gradient-to-br from-purple-500 to-pink-500 rounded-full flex items-center justify-center text-white font-semibold text-sm">
                {{ authStore.user?.display_name?.charAt(0).toUpperCase() || 'U' }}
              </div>
              <span class="text-sm font-medium text-gray-700">{{ authStore.userDisplayName }}</span>
              <svg class="w-4 h-4 text-gray-500" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z" clip-rule="evenodd"/>
              </svg>
            </button>

            <!-- Dropdown -->
            <div
              v-if="showUserMenu"
              class="absolute right-0 mt-2 w-48 bg-white rounded-lg shadow-xl border py-1 z-50"
            >
              <button
                @click="handleLogout"
                class="w-full text-left px-4 py-2 text-sm text-red-600 hover:bg-red-50 flex items-center gap-2"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"/>
                </svg>
                Logout
              </button>
            </div>
          </div>
        </div>
      </div>
    </nav>

    <!-- Router View -->
    <router-view />

    <!-- New Flask Modal -->
    <div v-if="showNewFlaskModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4" @click.self="showNewFlaskModal = false">
      <div class="bg-white rounded-2xl p-6 max-w-md w-full shadow-2xl">
        <div class="flex items-center justify-between mb-6">
          <h2 class="text-2xl font-bold text-gray-900">Create New Flask</h2>
          <button @click="showNewFlaskModal = false" class="text-gray-400 hover:text-gray-600">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Title *</label>
            <input
              v-model="newFlask.title"
              type="text"
              placeholder="My Video Project"
              class="w-full border border-gray-300 rounded-lg px-4 py-2.5 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          <!-- Video Source Type Selector -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Video Source *</label>
            <div class="flex gap-2">
              <button
                type="button"
                @click="videoSourceType = 'youtube'"
                :class="[
                  'flex-1 px-4 py-2 rounded-lg border-2 transition font-medium',
                  videoSourceType === 'youtube'
                    ? 'border-blue-500 bg-blue-50 text-blue-700'
                    : 'border-gray-300 bg-white text-gray-700 hover:border-gray-400'
                ]"
              >
                <svg class="w-5 h-5 mx-auto mb-1" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/>
                </svg>
                YouTube
              </button>
              <button
                type="button"
                @click="videoSourceType = 'upload'"
                :class="[
                  'flex-1 px-4 py-2 rounded-lg border-2 transition font-medium',
                  videoSourceType === 'upload'
                    ? 'border-blue-500 bg-blue-50 text-blue-700'
                    : 'border-gray-300 bg-white text-gray-700 hover:border-gray-400'
                ]"
              >
                <svg class="w-5 h-5 mx-auto mb-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"/>
                </svg>
                Upload File
              </button>
            </div>
          </div>

          <!-- YouTube URL Input -->
          <div v-if="videoSourceType === 'youtube'">
            <label class="block text-sm font-medium text-gray-700 mb-2">YouTube URL *</label>
            <input
              v-model="newFlask.video_url"
              type="text"
              placeholder="https://www.youtube.com/watch?v=..."
              class="w-full border border-gray-300 rounded-lg px-4 py-2.5 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
            <p class="text-xs text-gray-500 mt-1">Paste any YouTube video URL</p>
          </div>

          <!-- File Upload Input -->
          <div v-if="videoSourceType === 'upload'">
            <label class="block text-sm font-medium text-gray-700 mb-2">Upload Video File *</label>
            <div class="relative">
              <input
                type="file"
                ref="videoFileInput"
                @change="handleFileSelect"
                accept="video/*"
                class="hidden"
              />
              <button
                type="button"
                @click="$refs.videoFileInput.click()"
                class="w-full border-2 border-dashed border-gray-300 rounded-lg px-4 py-8 hover:border-blue-400 hover:bg-blue-50 transition text-center"
              >
                <svg v-if="!selectedFile" class="w-12 h-12 mx-auto text-gray-400 mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"/>
                </svg>
                <div v-if="selectedFile" class="flex items-center justify-center gap-2 text-blue-600">
                  <svg class="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                    <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/>
                  </svg>
                  <span class="font-medium">{{ selectedFile.name }}</span>
                </div>
                <p v-if="!selectedFile" class="text-sm text-gray-600 mt-2">Click to browse or drag & drop</p>
                <p v-if="!selectedFile" class="text-xs text-gray-500 mt-1">MP4, WebM, MOV (max 2GB)</p>
                <p v-if="selectedFile" class="text-xs text-gray-500 mt-1">{{ formatFileSize(selectedFile.size) }} • Click to change</p>
              </button>
            </div>
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Description (optional)</label>
            <textarea
              v-model="newFlask.description"
              placeholder="What's this project about?"
              rows="3"
              class="w-full border border-gray-300 rounded-lg px-4 py-2.5 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
            />
          </div>

          <div class="flex items-center gap-2">
            <input
              v-model="newFlask.is_public"
              type="checkbox"
              id="public"
              class="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
            />
            <label for="public" class="text-sm text-gray-700 cursor-pointer">Make this Flask public</label>
          </div>

          <!-- Upload Progress Bar -->
          <div v-if="creatingFlask && flaskStore.uploadProgress > 0" class="mt-4">
            <div class="flex items-center justify-between text-sm text-gray-600 mb-2">
              <span>Uploading video...</span>
              <span class="font-medium">{{ flaskStore.uploadProgress }}%</span>
            </div>
            <div class="w-full bg-gray-200 rounded-full h-2.5">
              <div
                class="bg-blue-600 h-2.5 rounded-full transition-all duration-300"
                :style="{ width: flaskStore.uploadProgress + '%' }"
              ></div>
            </div>
            <p class="text-xs text-gray-500 mt-1">Please wait while we process your video...</p>
          </div>
        </div>

        <div class="flex gap-3 mt-6">
          <button
            @click="showNewFlaskModal = false"
            class="flex-1 px-4 py-2.5 border border-gray-300 rounded-lg hover:bg-gray-50 transition font-medium"
          >
            Cancel
          </button>
          <button
            @click="createFlask"
            :disabled="!canCreateFlask || creatingFlask"
            class="flex-1 px-4 py-2.5 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition font-medium"
          >
            {{ creatingFlask ? 'Uploading...' : 'Create Flask' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Click outside to close user menu -->
    <div v-if="showUserMenu" class="fixed inset-0 z-40" @click="showUserMenu = false"></div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from './stores/auth'
import { useFlaskStore } from './stores/flask'

const router = useRouter()
const authStore = useAuthStore()
const flaskStore = useFlaskStore()

const showNewFlaskModal = ref(false)
const showUserMenu = ref(false)
const creatingFlask = ref(false)
const videoSourceType = ref('youtube')
const selectedFile = ref(null)
const videoFileInput = ref(null)

const newFlask = ref({
  title: '',
  video_url: '',
  description: '',
  is_public: false
})

const canCreateFlask = computed(() => {
  if (!newFlask.value.title) return false
  if (videoSourceType.value === 'youtube') {
    return !!newFlask.value.video_url
  } else {
    return !!selectedFile.value
  }
})

function handleFileSelect(event) {
  const file = event.target.files[0]
  if (file) {
    // Check file size (2GB limit - matches backend)
    const maxSize = 2 * 1024 * 1024 * 1024 // 2GB in bytes
    if (file.size > maxSize) {
      alert('File size exceeds 2GB limit. Please choose a smaller file.')
      event.target.value = ''
      return
    }
    selectedFile.value = file
    console.log(`File selected: ${file.name} (${formatFileSize(file.size)})`)
  }
}

function formatFileSize(bytes) {
  if (bytes === 0) return '0 Bytes'
  const k = 1024
  const sizes = ['Bytes', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i]
}

async function createFlask() {
  if (creatingFlask.value) return

  creatingFlask.value = true
  try {
    let response

    if (videoSourceType.value === 'upload' && selectedFile.value) {
      // Upload file version
      response = await flaskStore.createFlaskWithFile({
        title: newFlask.value.title,
        description: newFlask.value.description,
        is_public: newFlask.value.is_public,
        videoFile: selectedFile.value
      })
    } else {
      // YouTube URL version
      response = await flaskStore.createFlask({
        ...newFlask.value,
        video_source_type: 'youtube'
      })
    }

    // Reset form
    newFlask.value = {
      title: '',
      video_url: '',
      description: '',
      is_public: false
    }
    selectedFile.value = null
    if (videoFileInput.value) {
      videoFileInput.value.value = ''
    }
    showNewFlaskModal.value = false

    // Navigate to the new flask
    router.push(`/flask/${response.id}`)
  } catch (error) {
    console.error('Error creating flask:', error)
    // Show specific error message from store or generic message
    const errorMessage = flaskStore.error || error.message || 'Failed to create Flask. Please try again.'
    alert(errorMessage)
  } finally {
    creatingFlask.value = false
  }
}

async function handleLogout() {
  try {
    await authStore.logout()
    showUserMenu.value = false
    router.push('/auth')
  } catch (error) {
    console.error('Logout error:', error)
  }
}
</script>

<style scoped>
/* Additional styles if needed */
</style>