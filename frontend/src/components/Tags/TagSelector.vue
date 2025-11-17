<template>
  <!-- Flask.do Style Tag Selector -->
  <div class="tag-selector-flask">
    <!-- Tag Pills Display -->
    <div v-if="selectedTags.length > 0" class="flex flex-wrap gap-2 mb-3">
      <span
        v-for="tag in selectedTags"
        :key="tag.id"
        class="tag-pill group cursor-pointer animate-fade-in"
        :style="{ backgroundColor: tag.color }"
        @click="removeTag(tag.id)"
        :title="`Click to remove ${tag.name}`"
      >
        {{ tag.name }}
        <svg class="w-3 h-3 opacity-0 group-hover:opacity-100 transition-opacity" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
        </svg>
      </span>
    </div>

    <!-- Add Tag Button Flask.do Style -->
    <div class="relative inline-block">
      <button
        @click="showDropdown = !showDropdown"
        class="text-xs text-gray-400 hover:text-flask-blue flex items-center gap-1.5 transition-all duration-200 px-2 py-1 rounded hover:bg-dark-elevated"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        <span class="font-medium">{{ selectedTags.length === 0 ? 'Add Tag' : 'Add More' }}</span>
      </button>

      <!-- Dropdown Flask.do Style -->
      <div
        v-if="showDropdown"
        v-click-outside="closeDropdown"
        class="absolute left-0 mt-2 bg-dark-elevated border border-dark-border rounded-flask-lg shadow-flask-xl z-50 min-w-[240px] max-w-[320px] animate-fade-in-scale"
      >
        <!-- Header -->
        <div class="px-4 py-3 border-b border-dark-border">
          <h4 class="text-sm font-semibold text-white">Select Tags</h4>
        </div>

        <!-- Empty State -->
        <div v-if="availableTags.length === 0" class="p-6 text-center">
          <svg class="w-10 h-10 mx-auto mb-2 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z" />
          </svg>
          <p class="text-xs text-gray-400">No more tags available</p>
        </div>

        <!-- Tag List -->
        <div v-else class="p-2 max-h-72 overflow-y-auto">
          <button
            v-for="tag in availableTags"
            :key="tag.id"
            @click="assignTag(tag.id)"
            class="w-full flex items-center gap-3 px-3 py-2.5 hover:bg-dark-hover rounded-lg text-left transition-all duration-200 group"
          >
            <!-- Color Indicator -->
            <div
              class="w-8 h-8 rounded-lg flex-shrink-0 shadow-flask-sm group-hover:scale-110 transition-transform duration-200"
              :style="{ backgroundColor: tag.color }"
            ></div>

            <!-- Tag Info -->
            <div class="flex-1 min-w-0">
              <div class="text-sm font-medium text-white group-hover:text-flask-blue transition-colors">
                {{ tag.name }}
              </div>
              <div v-if="tag.description" class="text-xs text-gray-500 truncate">
                {{ tag.description }}
              </div>
            </div>

            <!-- Hover Icon -->
            <svg class="w-4 h-4 text-gray-600 opacity-0 group-hover:opacity-100 transition-opacity" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M10.293 5.293a1 1 0 011.414 0l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414-1.414L12.586 11H5a1 1 0 110-2h7.586l-2.293-2.293a1 1 0 010-1.414z" clip-rule="evenodd"/>
            </svg>
          </button>
        </div>

        <!-- Footer Tip -->
        <div class="px-4 py-2 border-t border-dark-border bg-dark-bg/50">
          <p class="text-xs text-gray-500">
            <svg class="w-3 h-3 inline mr-1" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/>
            </svg>
            Click to add, or manage tags in settings
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useFlaskStore } from '../../stores/flask'

const props = defineProps({
  commentId: {
    type: Number,
    required: true
  },
  initialTags: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['tagsUpdated'])

const flaskStore = useFlaskStore()
const showDropdown = ref(false)
const selectedTags = ref([...props.initialTags])

// Available tags (excluding already selected ones)
const availableTags = computed(() => {
  const selectedIds = new Set(selectedTags.value.map(t => t.id))
  return flaskStore.tags.filter(tag => !selectedIds.has(tag.id))
})

// Methods
async function assignTag(tagId) {
  try {
    const response = await flaskStore.assignTagToComment(props.commentId, tagId)

    // Update selectedTags from response
    if (response.tags) {
      selectedTags.value = response.tags
      emit('tagsUpdated', response.tags)
    }

    showDropdown.value = false
  } catch (error) {
    console.error('Failed to assign tag:', error)
    alert('Failed to assign tag. Please try again.')
  }
}

async function removeTag(tagId) {
  try {
    const response = await flaskStore.removeTagFromComment(props.commentId, tagId)

    // Update selectedTags from response
    if (response.tags) {
      selectedTags.value = response.tags
      emit('tagsUpdated', response.tags)
    }
  } catch (error) {
    console.error('Failed to remove tag:', error)
    alert('Failed to remove tag. Please try again.')
  }
}

function closeDropdown() {
  showDropdown.value = false
}

// Click outside directive
const vClickOutside = {
  mounted(el, binding) {
    el.clickOutsideEvent = (event) => {
      if (!(el === event.target || el.contains(event.target))) {
        binding.value()
      }
    }
    document.addEventListener('click', el.clickOutsideEvent)
  },
  unmounted(el) {
    document.removeEventListener('click', el.clickOutsideEvent)
  }
}
</script>

<style scoped>
.tag-selector {
  /* Additional styles if needed */
}
</style>
