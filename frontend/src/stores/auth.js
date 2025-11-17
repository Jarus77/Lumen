/**
 * Authentication Store
 * Manages user authentication state
 */
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5001/api'

export const useAuthStore = defineStore('auth', () => {
  // State
  const user = ref(null)
  const loading = ref(false)
  const error = ref(null)

  // Getters
  const isAuthenticated = computed(() => !!user.value)
  const userDisplayName = computed(() => user.value?.display_name || user.value?.username || 'Guest')

  // Actions
  async function register(userData) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.post(`${API_URL}/auth/register`, userData, {
        withCredentials: true
      })
      user.value = response.data.user
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Registration failed'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function login(credentials) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.post(`${API_URL}/auth/login`, credentials, {
        withCredentials: true
      })
      user.value = response.data.user
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Login failed'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function logout() {
    loading.value = true
    error.value = null
    try {
      await axios.post(`${API_URL}/auth/logout`, {}, {
        withCredentials: true
      })
      user.value = null
    } catch (err) {
      error.value = err.response?.data?.error || 'Logout failed'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function checkAuth() {
    loading.value = true
    try {
      const response = await axios.get(`${API_URL}/auth/check`, {
        withCredentials: true
      })
      if (response.data.authenticated) {
        user.value = response.data.user
      }
      return response.data.authenticated
    } catch (err) {
      console.error('Auth check failed:', err)
      return false
    } finally {
      loading.value = false
    }
  }

  async function updateProfile(profileData) {
    loading.value = true
    error.value = null
    try {
      const response = await axios.put(`${API_URL}/auth/me`, profileData, {
        withCredentials: true
      })
      user.value = response.data.user
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || 'Profile update failed'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    user,
    loading,
    error,
    isAuthenticated,
    userDisplayName,
    register,
    login,
    logout,
    checkAuth,
    updateProfile
  }
})
