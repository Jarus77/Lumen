<!-- ShareView.vue - Public Flask Sharing View -->
<template>
  <div class="h-screen flex flex-col bg-gray-900">
    <!-- Header -->
    <div class="bg-gray-800 text-white p-4 border-b border-gray-700">
      <div class="max-w-7xl mx-auto flex justify-between items-center">
        <div>
          <h1 class="text-2xl font-bold">{{ flask?.title || 'Shared Flask' }}</h1>
          <p class="text-gray-400 text-sm mt-1">Shared by a collaborator</p>
        </div>
        <div class="flex items-center gap-2 text-gray-400 text-sm">
          <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
            <path d="M13.586 3.586a2 2 0 112.828 2.828l-.793.793-2.828-2.828.793-.793zM11.379 5.793L3 14.172V17h2.828l8.38-8.379-2.83-2.828z" />
          </svg>
          <span>Shared View</span>
        </div>
      </div>
    </div>

    <!-- Main Content -->
    <div class="flex-1 flex gap-4 p-4 max-w-7xl mx-auto w-full">
      
      <!-- Video Player -->
      <div class="flex-1 flex flex-col">
        <div class="bg-black rounded-lg overflow-hidden flex-1 flex items-center justify-center">
          <div v-if="flask?.video_url" class="w-full h-full">
            <iframe 
              v-if="isYouTubeUrl(flask.video_url)"
              :src="getEmbedUrl(flask.video_url)"
              width="100%"
              height="100%"
              frameborder="0"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              allowfullscreen
            />
            <video 
              v-else
              ref="videoPlayer"
              controls
              class="w-full h-full"
              @timeupdate="onTimeUpdate"
            >
              <source :src="flask.video_url" type="video/mp4">
            </video>
          </div>
        </div>

        <!-- Timeline -->
        <div class="mt-4 bg-gray-800 rounded-lg p-4">
          <div class="flex items-center justify-between mb-2">
            <span class="text-white text-sm font-medium">Timeline</span>
            <span class="text-gray-400 text-sm">{{ formatTime(currentTime) }}</span>
          </div>
          
          <div class="relative bg-gray-700 h-12 rounded cursor-pointer group" @click="seekVideo">
            <div 
              v-for="comment in comments"
              :key="comment.id"
              class="absolute h-full w-1 bg-blue-500 hover:bg-blue-400"
              :style="{ left: `${(comment.timestamp / duration) * 100}%` }"
            />
            <div 
              class="absolute h-full bg-blue-600"
              :style="{ width: `${(currentTime / duration) * 100}%` }"
            />
          </div>
        </div>
      </div>

      <!-- Comments (Read-only view) -->
      <div class="w-80 flex flex-col">
        <div class="flex-1 bg-gray-800 rounded-lg p-4 overflow-y-auto">
          <h3 class="text-white font-bold mb-4">Comments ({{ comments.length }})</h3>
          
          <div v-if="comments.length === 0" class="text-gray-400 text-center py-8">
            <p>No comments yet</p>
          </div>

          <div v-for="comment in sortedComments" :key="comment.id" class="mb-4 p-3 bg-gray-700 rounded-lg">
            <div>
              <div class="flex items-center gap-2">
                <span class="text-blue-400 font-bold text-sm">{{ comment.author }}</span>
                <span class="text-gray-500 text-xs">{{ formatTime(comment.timestamp) }}</span>
              </div>
              <p class="text-white text-sm mt-2">{{ comment.text }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'

const route = useRoute()
const shareToken = route.params.token

const flask = ref(null)
const comments = ref([])
const currentTime = ref(0)
const duration = ref(0)
const videoPlayer = ref(null)

const API_URL = 'http://localhost:5000/api'

const sortedComments = computed(() => {
  return [...comments.value].sort((a, b) => a.timestamp - b.timestamp)
})

async function fetchSharedFlask() {
  try {
    // Search for flask by share token
    const response = await axios.get(`${API_URL}/flasks`)
    const found = response.data.find(f => f.share_token === shareToken)
    
    if (!found) {
      alert('Flask not found or access denied')
      return
    }
    
    flask.value = found
    
    // Get comments
    const commentsResponse = await axios.get(`${API_URL}/flasks/${found.id}/comments`)
    comments.value = commentsResponse.data
  } catch (error) {
    console.error('Error fetching shared flask:', error)
    alert('Failed to load flask')
  }
}

function onTimeUpdate(event) {
  currentTime.value = event.target.currentTime
}

function seekVideo(event) {
  const newTime = event.target.value
  currentTime.value = newTime
  if (videoPlayer.value) {
    videoPlayer.value.currentTime = newTime
  }
}

function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function isYouTubeUrl(url) {
  return url && (url.includes('youtube.com') || url.includes('youtu.be'))
}

function getEmbedUrl(url) {
  const videoId = url.match(/(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)/)
  if (videoId && videoId[1]) {
    return `https://www.youtube.com/embed/${videoId[1]}`
  }
  return url
}

onMounted(() => {
  fetchSharedFlask()
})
</script>