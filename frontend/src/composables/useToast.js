import { reactive } from 'vue'

// Global toast state
const toasts = reactive([])

let toastId = 0

export function useToast() {
  function showToast({ type = 'info', title = '', message, duration = 5000, position = 'bottom-right', persistent = false, closeable = true }) {
    const id = ++toastId

    const toast = {
      id,
      type,
      title,
      message,
      duration,
      position,
      persistent,
      closeable
    }

    toasts.push(toast)

    return id
  }

  function removeToast(id) {
    const index = toasts.findIndex(t => t.id === id)
    if (index > -1) {
      toasts.splice(index, 1)
    }
  }

  function success(message, title = '') {
    return showToast({ type: 'success', title, message, duration: 4000 })
  }

  function error(message, title = 'Error') {
    return showToast({ type: 'error', title, message, duration: 6000 })
  }

  function warning(message, title = 'Warning') {
    return showToast({ type: 'warning', title, message, duration: 5000 })
  }

  function info(message, title = '') {
    return showToast({ type: 'info', title, message, duration: 4000 })
  }

  function loading(message, title = 'Loading') {
    return showToast({ type: 'loading', title, message, persistent: true, closeable: false })
  }

  function clear() {
    toasts.splice(0, toasts.length)
  }

  return {
    toasts,
    showToast,
    removeToast,
    success,
    error,
    warning,
    info,
    loading,
    clear
  }
}
