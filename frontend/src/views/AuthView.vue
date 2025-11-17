<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-900 via-gray-900 to-purple-900 px-4">
    <div class="max-w-md w-full">
      <!-- Logo -->
      <div class="text-center mb-8">
        <div class="inline-flex items-center justify-center w-16 h-16 bg-blue-600 rounded-2xl mb-4">
          <span class="text-3xl font-bold text-white">F</span>
        </div>
        <h1 class="text-4xl font-bold text-white mb-2">Flask</h1>
        <p class="text-gray-400">Video collaboration made simple</p>
      </div>

      <!-- Auth Card -->
      <div class="bg-gray-800 rounded-2xl shadow-2xl p-8">
        <!-- Tabs -->
        <div class="flex gap-4 mb-6">
          <button
            @click="isLogin = true"
            :class="[
              'flex-1 py-2 font-medium rounded-lg transition',
              isLogin
                ? 'bg-blue-600 text-white'
                : 'text-gray-400 hover:text-white'
            ]"
          >
            Login
          </button>
          <button
            @click="isLogin = false"
            :class="[
              'flex-1 py-2 font-medium rounded-lg transition',
              !isLogin
                ? 'bg-blue-600 text-white'
                : 'text-gray-400 hover:text-white'
            ]"
          >
            Register
          </button>
        </div>

        <!-- Error Message -->
        <div v-if="authStore.error" class="mb-4 p-3 bg-red-900 bg-opacity-20 border border-red-600 rounded-lg">
          <p class="text-red-400 text-sm">{{ authStore.error }}</p>
        </div>

        <!-- Login Form -->
        <form v-if="isLogin" @submit.prevent="handleLogin" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Username or Email</label>
            <input
              v-model="loginForm.username"
              type="text"
              required
              class="w-full px-4 py-3 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Enter username or email"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Password</label>
            <input
              v-model="loginForm.password"
              type="password"
              required
              class="w-full px-4 py-3 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Enter password"
            />
          </div>

          <div class="flex items-center justify-between">
            <label class="flex items-center gap-2 text-sm text-gray-400 cursor-pointer">
              <input
                v-model="loginForm.remember"
                type="checkbox"
                class="rounded bg-gray-700 border-gray-600 text-blue-600 focus:ring-blue-500"
              />
              Remember me
            </label>
          </div>

          <button
            type="submit"
            :disabled="authStore.loading"
            class="w-full py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white font-medium rounded-lg transition"
          >
            {{ authStore.loading ? 'Logging in...' : 'Login' }}
          </button>
        </form>

        <!-- Register Form -->
        <form v-else @submit.prevent="handleRegister" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Username</label>
            <input
              v-model="registerForm.username"
              type="text"
              required
              class="w-full px-4 py-3 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Choose a username"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Email</label>
            <input
              v-model="registerForm.email"
              type="email"
              required
              class="w-full px-4 py-3 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Enter your email"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Display Name</label>
            <input
              v-model="registerForm.display_name"
              type="text"
              class="w-full px-4 py-3 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="How should we call you?"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Password</label>
            <input
              v-model="registerForm.password"
              type="password"
              required
              minlength="6"
              class="w-full px-4 py-3 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Choose a password (min 6 characters)"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Confirm Password</label>
            <input
              v-model="registerForm.confirmPassword"
              type="password"
              required
              class="w-full px-4 py-3 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Confirm your password"
            />
          </div>

          <button
            type="submit"
            :disabled="authStore.loading || !passwordsMatch"
            class="w-full py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white font-medium rounded-lg transition"
          >
            {{ authStore.loading ? 'Creating account...' : 'Create Account' }}
          </button>

          <p v-if="!passwordsMatch && registerForm.confirmPassword" class="text-red-400 text-sm">
            Passwords don't match
          </p>
        </form>

        <!-- Demo Account Info -->
        <div class="mt-6 p-4 bg-gray-700 bg-opacity-50 rounded-lg border border-gray-600">
          <p class="text-gray-300 text-sm font-medium mb-2">Demo Account:</p>
          <p class="text-gray-400 text-xs">Username: <span class="text-white">demo</span></p>
          <p class="text-gray-400 text-xs">Password: <span class="text-white">demo123</span></p>
        </div>
      </div>

      <!-- Footer -->
      <p class="text-center text-gray-500 text-sm mt-6">
        Flask - Notion + Loom for video collaboration
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const isLogin = ref(true)

const loginForm = ref({
  username: '',
  password: '',
  remember: false
})

const registerForm = ref({
  username: '',
  email: '',
  display_name: '',
  password: '',
  confirmPassword: ''
})

const passwordsMatch = computed(() => {
  return registerForm.value.password === registerForm.value.confirmPassword
})

async function handleLogin() {
  try {
    await authStore.login({
      username: loginForm.value.username,
      password: loginForm.value.password,
      remember: loginForm.value.remember
    })
    router.push('/')
  } catch (error) {
    console.error('Login failed:', error)
  }
}

async function handleRegister() {
  if (!passwordsMatch.value) {
    return
  }

  try {
    await authStore.register({
      username: registerForm.value.username,
      email: registerForm.value.email,
      display_name: registerForm.value.display_name || registerForm.value.username,
      password: registerForm.value.password
    })
    router.push('/')
  } catch (error) {
    console.error('Registration failed:', error)
  }
}
</script>

<style scoped>
/* Custom styles if needed */
</style>
