<template>
  <div class="max-w-7xl mx-auto px-4 py-8">
    <!-- Header -->
    <div class="mb-8">
      <h2 class="text-3xl font-bold text-gray-900">My Flasks</h2>
      <p class="text-gray-600 mt-2">Create and collaborate on video feedback</p>
    </div>

    <!-- Loading State -->
    <div v-if="flaskStore.loading" class="text-center py-12">
      <div class="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-600"></div>
      <p class="text-gray-500 mt-4">Loading your flasks...</p>
    </div>

    <!-- Empty State -->
    <div v-else-if="flaskStore.flasks.length === 0" class="text-center py-16 bg-gradient-to-br from-blue-50 to-purple-50 rounded-2xl border-2 border-dashed border-blue-200">
      <div class="max-w-lg mx-auto px-6">
        <!-- Animated Icon -->
        <div class="relative mb-6">
          <div class="absolute inset-0 flex items-center justify-center">
            <div class="w-32 h-32 bg-blue-200/50 rounded-full animate-pulse"></div>
          </div>
          <div class="relative">
            <svg class="w-20 h-20 mx-auto text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
            </svg>
          </div>
        </div>

        <!-- Heading -->
        <h3 class="text-3xl font-bold text-gray-900 mb-3">
          Welcome to Flask! 🎬
        </h3>

        <!-- Description -->
        <p class="text-gray-700 mb-8 text-lg leading-relaxed">
          Create your first Flask to start collaborating on videos with your team. Add comments, share feedback, and work together seamlessly.
        </p>

        <!-- Features List -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8 text-sm">
          <div class="bg-white/70 backdrop-blur-sm rounded-lg p-4 border border-blue-100">
            <div class="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-2">
              <svg class="w-5 h-5 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z"/>
              </svg>
            </div>
            <p class="font-semibold text-gray-900">Timestamped Comments</p>
            <p class="text-gray-600 mt-1">Add feedback at specific moments</p>
          </div>

          <div class="bg-white/70 backdrop-blur-sm rounded-lg p-4 border border-purple-100">
            <div class="w-10 h-10 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-2">
              <svg class="w-5 h-5 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"/>
              </svg>
            </div>
            <p class="font-semibold text-gray-900">Team Collaboration</p>
            <p class="text-gray-600 mt-1">Work together in real-time</p>
          </div>

          <div class="bg-white/70 backdrop-blur-sm rounded-lg p-4 border border-green-100">
            <div class="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-2">
              <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
              </svg>
            </div>
            <p class="font-semibold text-gray-900">Visual Timeline</p>
            <p class="text-gray-600 mt-1">See all feedback at a glance</p>
          </div>
        </div>

        <!-- CTA Button -->
        <button
          @click="$router.push('/create')"
          class="inline-flex items-center gap-2 px-8 py-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-xl font-semibold shadow-lg hover:shadow-xl hover:scale-105 transition-all duration-200"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
          </svg>
          Create Your First Flask
        </button>

        <p class="mt-4 text-sm text-gray-500">
          It only takes a minute to get started
        </p>
      </div>
    </div>

    <!-- Flasks Grid -->
    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div
        v-for="flask in flaskStore.flasks"
        :key="flask.id"
        class="relative bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow overflow-hidden group"
      >
        <!-- Video Thumbnail -->
        <div
          class="bg-gradient-to-br from-gray-200 to-gray-300 h-48 flex items-center justify-center overflow-hidden cursor-pointer"
          @click="navigateToFlask(flask.id)"
        >
          <img
            v-if="getThumbnailUrl(flask)"
            :src="getThumbnailUrl(flask)"
            :alt="flask.title"
            class="w-full h-full object-cover"
          />
          <div v-else class="flex flex-col items-center text-gray-400">
            <svg class="w-16 h-16 mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <span class="text-sm">No video</span>
          </div>

          <!-- Play Overlay -->
          <div class="absolute inset-0 bg-black bg-opacity-0 group-hover:bg-opacity-30 transition-all flex items-center justify-center">
            <div class="w-16 h-16 bg-white bg-opacity-0 group-hover:bg-opacity-90 rounded-full flex items-center justify-center transform scale-0 group-hover:scale-100 transition-transform">
              <svg class="w-8 h-8 text-blue-600 ml-1" fill="currentColor" viewBox="0 0 20 20">
                <path d="M6.3 2.841A1.5 1.5 0 004 4.11V15.89a1.5 1.5 0 002.3 1.269l9.344-5.89a1.5 1.5 0 000-2.538L6.3 2.84z"/>
              </svg>
            </div>
          </div>
        </div>

        <!-- Card Content -->
        <div class="p-5 cursor-pointer" @click="navigateToFlask(flask.id)">
          <div class="flex items-start justify-between mb-2">
            <h3 class="font-bold text-lg text-gray-900 line-clamp-2 flex-1">{{ flask.title }}</h3>
            <span v-if="flask.is_public" class="ml-2 flex-shrink-0 text-xs bg-green-100 text-green-700 px-2 py-1 rounded-full font-medium">
              Public
            </span>
            <span v-else class="ml-2 flex-shrink-0 text-xs bg-gray-100 text-gray-600 px-2 py-1 rounded-full font-medium">
              Private
            </span>
          </div>

          <p class="text-sm text-gray-600 mt-2 line-clamp-2 h-10">
            {{ flask.description || 'No description provided' }}
          </p>

          <!-- Meta Info -->
          <div class="flex items-center gap-4 mt-4 pt-4 border-t border-gray-100">
            <div class="flex items-center gap-1.5 text-sm text-gray-500">
              <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.841 8.841 0 01-4.083-.98L2 17l1.338-3.123C2.493 12.767 2 11.434 2 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM7 9H5v2h2V9zm8 0h-2v2h2V9zM9 9h2v2H9V9z" clip-rule="evenodd"/>
              </svg>
              {{ flask.comments_count || 0 }}
            </div>

            <div class="flex items-center gap-1.5 text-sm text-gray-500">
              <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
              </svg>
              {{ formatDate(flask.created_at) }}
            </div>
          </div>
        </div>

        <!-- Delete Button -->
        <div class="absolute top-3 right-3">
          <button
            @click.stop="handleDelete(flask.id)"
            class="w-8 h-8 bg-white bg-opacity-0 group-hover:bg-opacity-100 text-red-500 rounded-lg flex items-center justify-center opacity-0 group-hover:opacity-100 transition-all hover:bg-red-50 shadow-lg"
            title="Delete Flask"
          >
            <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clip-rule="evenodd" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useFlaskStore } from '../stores/flask'

const router = useRouter()
const flaskStore = useFlaskStore()

onMounted(async () => {
  await flaskStore.fetchFlasks()
})

function navigateToFlask(flaskId) {
  router.push(`/flask/${flaskId}`)
}

async function handleDelete(flaskId) {
  if (confirm('Are you sure you want to delete this Flask? This action cannot be undone.')) {
    try {
      await flaskStore.deleteFlask(flaskId)
    } catch (error) {
      console.error('Error deleting flask:', error)
      alert('Failed to delete Flask. Please try again.')
    }
  }
}

function getThumbnailUrl(flask) {
  // If flask has a thumbnail_url from backend, use it
  if (flask.thumbnail_url) {
    return `http://localhost:5001${flask.thumbnail_url}`
  }

  // Otherwise, try to get YouTube thumbnail
  if (flask.video_url) {
    const videoId = flask.video_url.match(/(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)/)
    if (videoId && videoId[1]) {
      return `https://img.youtube.com/vi/${videoId[1]}/mqdefault.jpg`
    }
  }

  return null
}

function formatDate(dateString) {
  if (!dateString) return ''
  const date = new Date(dateString)
  const now = new Date()
  const diffTime = Math.abs(now - date)
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))

  if (diffDays === 1) return 'Today'
  if (diffDays === 2) return 'Yesterday'
  if (diffDays < 7) return `${diffDays} days ago`
  if (diffDays < 30) return `${Math.floor(diffDays / 7)} weeks ago`
  return date.toLocaleDateString()
}
</script>

<style scoped>
.line-clamp-2 {
  overflow: hidden;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.animate-spin {
  animation: spin 1s linear infinite;
}
</style>
