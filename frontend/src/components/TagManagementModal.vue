<template>
  <div v-if="show" class="fixed inset-0 bg-black/75 backdrop-blur-sm z-50 flex items-center justify-center p-4" @click.self="emit('close')">
    <div class="bg-gray-900 rounded-2xl p-6 max-w-2xl w-full border border-gray-800 shadow-2xl max-h-[80vh] overflow-y-auto">
      <!-- Header -->
      <div class="flex items-center justify-between mb-6">
        <h2 class="text-2xl font-bold text-white">Manage Tags</h2>
        <button @click="emit('close')" class="text-gray-400 hover:text-white transition-colors">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
          </svg>
        </button>
      </div>

      <!-- Create New Tag Form -->
      <div class="mb-6 p-4 bg-gray-800 rounded-lg border border-gray-700">
        <h3 class="text-lg font-semibold text-white mb-4">Create New Tag</h3>
        <div class="flex gap-3">
          <input
            v-model="newTagName"
            type="text"
            placeholder="Tag name..."
            class="flex-1 px-4 py-2 bg-gray-900 text-white rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none placeholder-gray-500"
            @keyup.enter="handleCreateTag"
          />

          <!-- Color Picker -->
          <div class="relative">
            <button
              @click="showColorPicker = !showColorPicker"
              class="w-12 h-10 rounded-lg border-2 border-gray-700 hover:border-gray-600 transition-colors"
              :style="{ backgroundColor: newTagColor }"
              title="Choose color"
            ></button>

            <!-- Color Options Dropdown -->
            <div v-if="showColorPicker" class="absolute top-12 right-0 bg-gray-800 rounded-lg border border-gray-700 p-3 shadow-xl z-10">
              <div class="grid grid-cols-5 gap-2">
                <button
                  v-for="color in predefinedColors"
                  :key="color"
                  @click="selectColor(color)"
                  class="w-8 h-8 rounded-full border-2 transition-transform hover:scale-110"
                  :class="newTagColor === color ? 'border-white scale-110' : 'border-gray-600'"
                  :style="{ backgroundColor: color }"
                ></button>
              </div>
            </div>
          </div>

          <button
            @click="handleCreateTag"
            :disabled="!newTagName.trim()"
            class="px-6 py-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-700 disabled:cursor-not-allowed text-white rounded-lg font-medium transition-colors"
          >
            Create
          </button>
        </div>
      </div>

      <!-- Existing Tags List -->
      <div>
        <h3 class="text-lg font-semibold text-white mb-4">Existing Tags ({{ tags.length }})</h3>
        <div v-if="tags.length === 0" class="text-center py-8 text-gray-500">
          <svg class="w-16 h-16 mx-auto mb-3 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
          </svg>
          <p>No tags yet. Create your first tag above!</p>
        </div>

        <div v-else class="space-y-2">
          <div
            v-for="tag in tags"
            :key="tag.id"
            class="flex items-center justify-between p-3 bg-gray-800 rounded-lg border border-gray-700 hover:border-gray-600 transition-colors"
          >
            <div class="flex items-center gap-3">
              <div
                class="px-3 py-1 rounded-full text-white font-medium text-sm"
                :style="{
                  backgroundColor: tag.color,
                  boxShadow: `0 0 15px ${tag.color}33`
                }"
              >
                {{ tag.name }}
              </div>
              <span class="text-gray-400 text-sm">{{ tag.color }}</span>
            </div>

            <button
              @click="handleDeleteTag(tag)"
              class="text-red-400 hover:text-red-300 transition-colors"
              title="Delete tag"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useFlaskStore } from '../stores/flask'

const props = defineProps({
  show: {
    type: Boolean,
    default: false
  },
  flaskId: {
    type: Number,
    required: true
  }
})

const emit = defineEmits(['close', 'tag-created'])

const flaskStore = useFlaskStore()

// Form state
const newTagName = ref('')
const newTagColor = ref('#60A5FA')
const showColorPicker = ref(false)

// Predefined Flask color palette
const predefinedColors = [
  '#60A5FA', // Flask Blue
  '#4ADE80', // Flask Green (Done)
  '#FB7185', // Flask Red (Important)
  '#A78BFA', // Flask Purple
  '#F97316', // Orange
  '#FBBF24', // Yellow
  '#EC4899', // Pink
  '#8B5CF6', // Violet
  '#06B6D4', // Cyan
  '#10B981', // Emerald
  '#F59E0B', // Amber
  '#EF4444', // Red
  '#3B82F6', // Blue
  '#6366F1', // Indigo
  '#14B8A6', // Teal
]

const tags = ref([])

// Watch for modal open to fetch tags
watch(() => props.show, async (isShown) => {
  if (isShown) {
    await fetchTags()
  }
})

async function fetchTags() {
  await flaskStore.fetchTags(props.flaskId)
  tags.value = flaskStore.tags
}

function selectColor(color) {
  newTagColor.value = color
  showColorPicker.value = false
}

async function handleCreateTag() {
  if (!newTagName.value.trim()) return

  try {
    const newTag = await flaskStore.createTag(props.flaskId, {
      name: newTagName.value.trim(),
      color: newTagColor.value
    })

    // Refresh tags list
    await fetchTags()

    // Reset form
    newTagName.value = ''
    newTagColor.value = '#60A5FA'

    emit('tag-created', newTag)

    console.log('✅ Tag created:', newTag)
  } catch (error) {
    console.error('Failed to create tag:', error)
    alert('Failed to create tag. Please try again.')
  }
}

async function handleDeleteTag(tag) {
  if (!confirm(`Delete tag "${tag.name}"? This will remove it from all comments.`)) {
    return
  }

  try {
    await flaskStore.deleteTag(tag.id)
    await fetchTags()
    console.log('✅ Tag deleted:', tag.name)
  } catch (error) {
    console.error('Failed to delete tag:', error)
    alert('Failed to delete tag. Please try again.')
  }
}
</script>

<style scoped>
/* Custom scrollbar for modal */
div::-webkit-scrollbar {
  width: 6px;
}

div::-webkit-scrollbar-track {
  background: #1F2937;
}

div::-webkit-scrollbar-thumb {
  background: #374151;
  border-radius: 3px;
}

div::-webkit-scrollbar-thumb:hover {
  background: #4B5563;
}
</style>
