/**
 * Flask Store
 * Manages Flask projects, comments, and WebSocket connections
 */
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import axios from 'axios'
import { io } from 'socket.io-client'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5001/api'
const SOCKET_URL = import.meta.env.VITE_WS_URL || 'http://localhost:5001'

export const useFlaskStore = defineStore('flask', () => {
  // State
  const flasks = ref([])
  const currentFlask = ref(null)
  const comments = ref([])
  const tags = ref([])
  const activeUsers = ref([])
  const typingUsers = ref([])
  const syncMode = ref({ enabled: false, host: null })
  const socket = ref(null)
  const loading = ref(false)
  const error = ref(null)
  const uploadProgress = ref(0)

  // Getters
  const sortedComments = computed(() => {
    return [...comments.value].sort((a, b) => a.timestamp - b.timestamp)
  })

  const commentsByTimestamp = computed(() => {
    const map = new Map()
    comments.value.forEach(comment => {
      const time = Math.floor(comment.timestamp)
      if (!map.has(time)) {
        map.set(time, [])
      }
      map.get(time).push(comment)
    })
    return map
  })

  // Actions - Flask CRUD
  async function fetchFlasks() {
    loading.value = true
    error.value = null
    try {
      const response = await axios.get(`${API_URL}/flasks`, {
        withCredentials: true
      })
      flasks.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to fetch flasks'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function fetchFlask(flaskId) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.get(`${API_URL}/flasks/${flaskId}`, {
        withCredentials: true
      })
      currentFlask.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to fetch flask'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function createFlask(flaskData) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.post(`${API_URL}/flasks`, flaskData, {
        withCredentials: true
      })
      flasks.value.unshift(response.data)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to create flask'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function createFlaskWithFile(flaskData) {
    loading.value = true
    error.value = null
    uploadProgress.value = 0

    try {
      // File validation
      const file = flaskData.videoFile
      const maxSize = 500 * 1024 * 1024 // 500MB
      const allowedTypes = ['video/mp4', 'video/quicktime', 'video/x-msvideo', 'video/webm', 'video/x-matroska']

      if (!file) {
        throw new Error('No video file provided')
      }

      if (file.size > maxSize) {
        throw new Error('File size exceeds 500MB limit')
      }

      if (!allowedTypes.includes(file.type)) {
        throw new Error('Invalid file type. Allowed types: MP4, MOV, AVI, WEBM, MKV')
      }

      const formData = new FormData()
      formData.append('title', flaskData.title)
      formData.append('description', flaskData.description || '')
      formData.append('is_public', flaskData.is_public)
      formData.append('video_source_type', 'upload')
      formData.append('video', file)

      const response = await axios.post(`${API_URL}/flasks/upload`, formData, {
        withCredentials: true,
        headers: {
          'Content-Type': 'multipart/form-data'
        },
        onUploadProgress: (progressEvent) => {
          const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total)
          uploadProgress.value = percentCompleted
          console.log(`Upload progress: ${percentCompleted}%`)
        }
      })
      flasks.value.unshift(response.data)
      uploadProgress.value = 100
      return response.data
    } catch (err) {
      uploadProgress.value = 0
      error.value = err.message || err.response?.data?.error || 'Failed to upload video'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function updateFlask(flaskId, flaskData) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.put(`${API_URL}/flasks/${flaskId}`, flaskData, {
        withCredentials: true
      })

      // Update in list
      const index = flasks.value.findIndex(f => f.id === flaskId)
      if (index !== -1) {
        flasks.value[index] = response.data
      }

      // Update current flask
      if (currentFlask.value?.id === flaskId) {
        currentFlask.value = response.data
      }

      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to update flask'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function deleteFlask(flaskId) {
    loading.value = true
    error.value = null
    try {
      await axios.delete(`${API_URL}/flasks/${flaskId}`, {
        withCredentials: true
      })
      flasks.value = flasks.value.filter(f => f.id !== flaskId)
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to delete flask'
      throw err
    } finally {
      loading.value = false
    }
  }

  // Actions - Comments
  async function fetchComments(flaskId) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.get(`${API_URL}/flasks/${flaskId}/comments`, {
        withCredentials: true
      })
      comments.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to fetch comments'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function createComment(flaskId, commentData) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.post(`${API_URL}/flasks/${flaskId}/comments`, commentData, {
        withCredentials: true
      })
      // Comment will be added via WebSocket event
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to create comment'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function createRecordingComment(flaskId, recordingData) {
    loading.value = true
    error.value = null
    try {
      const formData = new FormData()
      formData.append('video', recordingData.blob, 'recording.webm')
      formData.append('timestamp', recordingData.timestamp)
      formData.append('comment_type', 'video')
      formData.append('text', recordingData.text || '')

      const response = await axios.post(`${API_URL}/flasks/${flaskId}/comments/recording`, formData, {
        withCredentials: true,
        headers: { 'Content-Type': 'multipart/form-data' },
        onUploadProgress: (progressEvent) => {
          const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total)
          console.log(`Recording upload progress: ${percentCompleted}%`)
        }
      })

      // Comment will be added via WebSocket event, but also add to local state
      comments.value.push(response.data)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to upload recording'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function updateComment(commentId, commentData) {
    try {
      const response = await axios.put(`${API_URL}/comments/${commentId}`, commentData, {
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to update comment'
      throw err
    }
  }

  async function updateCommentPosition(commentId, x, y) {
    try {
      const response = await axios.put(`${API_URL}/comments/${commentId}`, {
        canvas_x: x,
        canvas_y: y
      }, {
        withCredentials: true
      })

      // Update local state
      const comment = comments.value.find(c => c.id === commentId)
      if (comment) {
        comment.canvas_x = x
        comment.canvas_y = y
      }

      return response.data
    } catch (err) {
      console.error('Failed to update comment position:', err)
      throw err
    }
  }

  async function deleteComment(commentId) {
    try {
      await axios.delete(`${API_URL}/comments/${commentId}`, {
        withCredentials: true
      })
      // Comment will be removed via WebSocket event
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to delete comment'
      throw err
    }
  }

  async function resolveComment(commentId, isResolved = true) {
    try {
      const response = await axios.post(`${API_URL}/comments/${commentId}/resolve`,
        { is_resolved: isResolved },
        { withCredentials: true }
      )
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to resolve comment'
      throw err
    }
  }

  async function getReplies(commentId) {
    try {
      const response = await axios.get(`${API_URL}/comments/${commentId}/replies`, {
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to fetch replies'
      throw err
    }
  }

  // Actions - Reactions
  async function addReaction(commentId, emoji) {
    try {
      const response = await axios.post(`${API_URL}/comments/${commentId}/reactions`,
        { emoji },
        { withCredentials: true }
      )

      // Update the comment in the comments list with new reactions
      const commentIndex = comments.value.findIndex(c => c.id === commentId)
      if (commentIndex !== -1) {
        comments.value[commentIndex] = response.data.comment
      }

      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to add reaction'
      throw err
    }
  }

  // Actions - Tags
  async function fetchTags(flaskId) {
    try {
      const response = await axios.get(`${API_URL}/flasks/${flaskId}/tags`, {
        withCredentials: true
      })
      tags.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to fetch tags'
      throw err
    }
  }

  async function createTag(flaskId, tagData) {
    try {
      const response = await axios.post(`${API_URL}/flasks/${flaskId}/tags`, tagData, {
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to create tag'
      throw err
    }
  }

  async function updateTag(tagId, tagData) {
    try {
      const response = await axios.put(`${API_URL}/tags/${tagId}`, tagData, {
        withCredentials: true
      })
      // Update local tags array
      const index = tags.value.findIndex(t => t.id === tagId)
      if (index !== -1) {
        tags.value[index] = response.data
      }
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to update tag'
      throw err
    }
  }

  async function deleteTag(tagId) {
    try {
      await axios.delete(`${API_URL}/tags/${tagId}`, {
        withCredentials: true
      })
      // Remove from local tags array
      tags.value = tags.value.filter(t => t.id !== tagId)
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to delete tag'
      throw err
    }
  }

  async function assignTagToComment(commentId, tagId) {
    try {
      const response = await axios.post(`${API_URL}/comments/${commentId}/tags`, {
        tag_id: tagId
      }, {
        withCredentials: true
      })
      // Update local comment
      const comment = comments.value.find(c => c.id === commentId)
      if (comment && response.data.tags) {
        comment.tags = response.data.tags
      }
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to assign tag'
      throw err
    }
  }

  async function removeTagFromComment(commentId, tagId) {
    try {
      const response = await axios.delete(`${API_URL}/comments/${commentId}/tags/${tagId}`, {
        withCredentials: true
      })
      // Update local comment
      const comment = comments.value.find(c => c.id === commentId)
      if (comment && response.data.tags) {
        comment.tags = response.data.tags
      }
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to remove tag'
      throw err
    }
  }

  // Actions - Canvas Elements
  async function fetchCanvasElements(flaskId, timestamp = null) {
    try {
      const params = timestamp !== null ? { timestamp } : {}
      const response = await axios.get(`${API_URL}/flasks/${flaskId}/canvas`, {
        params,
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to fetch canvas elements'
      throw err
    }
  }

  async function saveCanvasBatch(flaskId, timestamp, canvasData) {
    try {
      const response = await axios.post(`${API_URL}/flasks/${flaskId}/canvas/batch`, {
        timestamp,
        canvas_data: canvasData
      }, {
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to save canvas'
      throw err
    }
  }

  async function createCanvasElement(flaskId, elementData) {
    try {
      const response = await axios.post(`${API_URL}/flasks/${flaskId}/canvas`, elementData, {
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to create canvas element'
      throw err
    }
  }

  async function updateCanvasElement(elementId, elementData) {
    try {
      const response = await axios.put(`${API_URL}/canvas/${elementId}`, elementData, {
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to update canvas element'
      throw err
    }
  }

  async function deleteCanvasElement(elementId) {
    try {
      await axios.delete(`${API_URL}/canvas/${elementId}`, {
        withCredentials: true
      })
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to delete canvas element'
      throw err
    }
  }

  async function getCanvasTimestamps(flaskId) {
    try {
      const response = await axios.get(`${API_URL}/flasks/${flaskId}/canvas/timestamps`, {
        withCredentials: true
      })
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to fetch canvas timestamps'
      throw err
    }
  }

  // WebSocket Actions
  function connectSocket() {
    if (socket.value?.connected) return

    socket.value = io(SOCKET_URL, {
      withCredentials: true,
      transports: ['websocket', 'polling']
    })

    socket.value.on('connect', () => {
      console.log('✅ WebSocket connected')
    })

    socket.value.on('disconnect', () => {
      console.log('❌ WebSocket disconnected')
    })

    socket.value.on('connected', (data) => {
      console.log('Connected:', data.message)
    })

    // Listen for real-time events
    socket.value.on('comment_created', (comment) => {
      comments.value.push(comment)
    })

    socket.value.on('comment_updated', (comment) => {
      const index = comments.value.findIndex(c => c.id === comment.id)
      if (index !== -1) {
        comments.value[index] = comment
      }
    })

    socket.value.on('comment_deleted', (data) => {
      comments.value = comments.value.filter(c => c.id !== data.id)
    })

    socket.value.on('joined_flask', (data) => {
      console.log('You joined Flask:', data.flask_id)
      // Reset active users when you join
      activeUsers.value = [data.user]
    })

    socket.value.on('user_joined', (data) => {
      console.log('User joined:', data.user.display_name)
      if (!activeUsers.value.find(u => u.id === data.user.id)) {
        activeUsers.value.push(data.user)
      }
    })

    socket.value.on('user_left', (data) => {
      console.log('User left:', data.user.display_name)
      activeUsers.value = activeUsers.value.filter(u => u.id !== data.user.id)
    })

    // Typing indicators
    socket.value.on('user_typing', (data) => {
      const existingTyping = typingUsers.value.find(t => t.user.id === data.user.id)
      if (!existingTyping) {
        typingUsers.value.push({
          user: data.user,
          comment_id: data.comment_id,
          timestamp: Date.now()
        })
      }

      // Auto-remove after 3 seconds
      setTimeout(() => {
        typingUsers.value = typingUsers.value.filter(t => t.user.id !== data.user.id)
      }, 3000)
    })

    socket.value.on('user_stopped_typing', (data) => {
      typingUsers.value = typingUsers.value.filter(t => t.user.id !== data.user_id)
    })

    // Video sync mode
    socket.value.on('sync_mode_changed', (data) => {
      syncMode.value = {
        enabled: data.enabled,
        host: data.host
      }
      console.log('Sync mode:', data.enabled ? 'enabled' : 'disabled')
    })

    socket.value.on('video_play', (data) => {
      console.log('Host played video at:', data.timestamp)
    })

    socket.value.on('video_pause', (data) => {
      console.log('Host paused video at:', data.timestamp)
    })

    socket.value.on('flask_updated', (flask) => {
      if (currentFlask.value?.id === flask.id) {
        currentFlask.value = flask
      }
    })

    socket.value.on('tag_created', (tag) => {
      tags.value.push(tag)
    })

    socket.value.on('tag_updated', (tag) => {
      const index = tags.value.findIndex(t => t.id === tag.id)
      if (index !== -1) {
        tags.value[index] = tag
      }
    })

    socket.value.on('tag_deleted', (data) => {
      tags.value = tags.value.filter(t => t.id !== data.tag_id)
    })

    socket.value.on('comment_tag_assigned', (data) => {
      const comment = comments.value.find(c => c.id === data.comment_id)
      if (comment) {
        if (!comment.tags) {
          comment.tags = []
        }
        // Add tag if not already present
        if (!comment.tags.find(t => t.id === data.tag.id)) {
          comment.tags.push(data.tag)
        }
      }
    })

    socket.value.on('comment_tag_removed', (data) => {
      const comment = comments.value.find(c => c.id === data.comment_id)
      if (comment && comment.tags) {
        comment.tags = comment.tags.filter(t => t.id !== data.tag_id)
      }
    })

    // Canvas events
    socket.value.on('canvas_element_created', (element) => {
      console.log('Canvas element created:', element)
    })

    socket.value.on('canvas_element_updated', (element) => {
      console.log('Canvas element updated:', element)
    })

    socket.value.on('canvas_element_deleted', (data) => {
      console.log('Canvas element deleted:', data.id)
    })

    socket.value.on('canvas_updated', (data) => {
      console.log('Canvas updated at timestamp:', data.timestamp)
    })

    socket.value.on('canvas_draw_update', (data) => {
      console.log('Real-time canvas drawing from:', data.user?.display_name)
    })

    socket.value.on('canvas_opened', (data) => {
      console.log('User opened canvas:', data.user?.display_name, 'at', data.timestamp)
    })

    socket.value.on('canvas_closed', (data) => {
      console.log('User closed canvas:', data.user?.display_name)
    })
  }

  function joinFlask(flaskId) {
    if (!socket.value?.connected) {
      connectSocket()
    }
    socket.value?.emit('join_flask', { flask_id: flaskId })
  }

  function leaveFlask(flaskId) {
    socket.value?.emit('leave_flask', { flask_id: flaskId })
    activeUsers.value = []
  }

  function disconnectSocket() {
    if (socket.value) {
      socket.value.disconnect()
      socket.value = null
    }
  }

  function emitVideoSeek(flaskId, timestamp) {
    socket.value?.emit('video_seek', { flask_id: flaskId, timestamp })
  }

  function emitCanvasDrawing(flaskId, drawingData) {
    socket.value?.emit('canvas_drawing', { flask_id: flaskId, drawing_data: drawingData })
  }

  function emitCanvasOpen(flaskId, timestamp) {
    socket.value?.emit('canvas_open', { flask_id: flaskId, timestamp })
  }

  function emitCanvasClose(flaskId) {
    socket.value?.emit('canvas_close', { flask_id: flaskId })
  }

  function emitTypingStart(flaskId, commentId = null) {
    socket.value?.emit('typing_start', { flask_id: flaskId, comment_id: commentId })
  }

  function emitTypingStop(flaskId) {
    socket.value?.emit('typing_stop', { flask_id: flaskId })
  }

  function toggleSyncMode(flaskId, enabled) {
    socket.value?.emit('sync_mode_toggle', { flask_id: flaskId, enabled })
  }

  function emitPlayVideo(flaskId, timestamp) {
    socket.value?.emit('play_video', { flask_id: flaskId, timestamp })
  }

  function emitPauseVideo(flaskId, timestamp) {
    socket.value?.emit('pause_video', { flask_id: flaskId, timestamp })
  }

  return {
    flasks,
    currentFlask,
    comments,
    tags,
    activeUsers,
    typingUsers,
    syncMode,
    socket,
    loading,
    error,
    uploadProgress,
    sortedComments,
    commentsByTimestamp,
    fetchFlasks,
    fetchFlask,
    createFlask,
    createFlaskWithFile,
    updateFlask,
    deleteFlask,
    fetchComments,
    createComment,
    createRecordingComment,
    updateComment,
    updateCommentPosition,
    deleteComment,
    resolveComment,
    getReplies,
    addReaction,
    fetchTags,
    createTag,
    updateTag,
    deleteTag,
    assignTagToComment,
    removeTagFromComment,
    fetchCanvasElements,
    saveCanvasBatch,
    createCanvasElement,
    updateCanvasElement,
    deleteCanvasElement,
    getCanvasTimestamps,
    connectSocket,
    joinFlask,
    leaveFlask,
    disconnectSocket,
    emitVideoSeek,
    emitCanvasDrawing,
    emitCanvasOpen,
    emitCanvasClose,
    emitTypingStart,
    emitTypingStop,
    toggleSyncMode,
    emitPlayVideo,
    emitPauseVideo
  }
})
