// router/index.js - Vue Router Configuration
import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import DashboardView from '../views/DashboardView.vue'
import FlaskEditorView from '../views/FlaskEditorView.vue'
import ShareView from '../views/ShareView.vue'
import AuthView from '../views/AuthView.vue'

const routes = [
  {
    path: '/auth',
    name: 'Auth',
    component: AuthView,
    meta: { requiresGuest: true }
  },
  {
    path: '/',
    name: 'Dashboard',
    component: DashboardView,
    meta: { requiresAuth: true }
  },
  {
    path: '/flask/:id',
    name: 'FlaskEditor',
    component: FlaskEditorView,
    meta: { requiresAuth: true }
  },
  {
    path: '/share/:token',
    name: 'Share',
    component: ShareView
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Navigation guards
router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore()

  // Wait for auth check to complete if not loaded
  if (authStore.user === null && !authStore.loading) {
    try {
      await authStore.checkAuth()
    } catch (error) {
      console.error('Auth check failed:', error)
      // Continue with navigation even if auth check fails
    }
  }

  // Wait for loading to complete
  while (authStore.loading) {
    await new Promise(resolve => setTimeout(resolve, 50))
  }

  // Redirect to auth if route requires authentication
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/auth')
  }
  // Redirect to dashboard if already authenticated and trying to access auth page
  else if (to.meta.requiresGuest && authStore.isAuthenticated) {
    next('/')
  }
  // Allow navigation
  else {
    next()
  }
})

export default router