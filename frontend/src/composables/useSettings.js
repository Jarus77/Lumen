import { reactive, watch } from 'vue'

// Default settings
const defaultSettings = {
  // Keyboard shortcuts
  shortcuts: {
    playPause: ' ', // Space
    seekBackward5: 'ArrowLeft',
    seekForward5: 'ArrowRight',
    seekBackward10: 'j',
    seekForward10: 'l',
    pause: 'k',
    focusComment: 'c',
    toggleFullscreen: 'f',
    undo: 'z', // With Ctrl/Cmd
    redo: 'y'  // With Ctrl/Cmd
  },

  // Comment settings
  defaultCommentType: 'text', // 'text' or 'video'
  autoPlayComments: false,

  // Tag settings
  customTagColors: {}, // { tagId: color }

  // UI preferences
  theme: 'dark', // 'dark' or 'light'
  showTimestamps: true,
  compactMode: false,

  // Notification preferences
  enableNotifications: true,
  notificationSound: false
}

// Load settings from localStorage
function loadSettings() {
  try {
    const saved = localStorage.getItem('flask_editor_settings')
    if (saved) {
      const parsed = JSON.parse(saved)
      return { ...defaultSettings, ...parsed }
    }
  } catch (error) {
    console.error('Failed to load settings:', error)
  }
  return { ...defaultSettings }
}

// Global settings state
const settings = reactive(loadSettings())

// Save settings to localStorage
function saveSettings() {
  try {
    localStorage.setItem('flask_editor_settings', JSON.stringify(settings))
  } catch (error) {
    console.error('Failed to save settings:', error)
  }
}

// Watch for changes and auto-save
watch(settings, () => {
  saveSettings()
}, { deep: true })

export function useSettings() {
  function updateSetting(key, value) {
    const keys = key.split('.')
    let target = settings

    for (let i = 0; i < keys.length - 1; i++) {
      if (!target[keys[i]]) {
        target[keys[i]] = {}
      }
      target = target[keys[i]]
    }

    target[keys[keys.length - 1]] = value
  }

  function getSetting(key) {
    const keys = key.split('.')
    let value = settings

    for (const k of keys) {
      if (value && typeof value === 'object' && k in value) {
        value = value[k]
      } else {
        return undefined
      }
    }

    return value
  }

  function resetSettings() {
    Object.assign(settings, defaultSettings)
  }

  function resetToDefault(key) {
    const keys = key.split('.')
    let defaultValue = defaultSettings
    let target = settings

    for (let i = 0; i < keys.length - 1; i++) {
      defaultValue = defaultValue[keys[i]]
      target = target[keys[i]]
    }

    const lastKey = keys[keys.length - 1]
    target[lastKey] = defaultValue[lastKey]
  }

  function setTagColor(tagId, color) {
    if (!settings.customTagColors) {
      settings.customTagColors = {}
    }
    settings.customTagColors[tagId] = color
  }

  function getTagColor(tagId, defaultColor) {
    return settings.customTagColors?.[tagId] || defaultColor
  }

  function exportSettings() {
    return JSON.stringify(settings, null, 2)
  }

  function importSettings(jsonString) {
    try {
      const imported = JSON.parse(jsonString)
      Object.assign(settings, imported)
      return true
    } catch (error) {
      console.error('Failed to import settings:', error)
      return false
    }
  }

  return {
    settings,
    updateSetting,
    getSetting,
    resetSettings,
    resetToDefault,
    setTagColor,
    getTagColor,
    exportSettings,
    importSettings
  }
}
