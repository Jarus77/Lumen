<template>
  <div class="tag-filter">
    <div class="flex items-center gap-2 flex-wrap">
      <span class="text-xs text-gray-400 font-medium">Filter:</span>

      <!-- All Tags Button -->
      <button
        @click="clearFilters"
        :class="[
          'px-3 py-1.5 rounded-full text-xs font-medium transition-colors',
          selectedTagIds.length === 0
            ? 'bg-blue-600 text-white'
            : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
        ]"
      >
        All
      </button>

      <!-- Individual Tag Filters -->
      <button
        v-for="tag in flaskStore.tags"
        :key="tag.id"
        @click="toggleTag(tag.id)"
        :class="[
          'px-3 py-1.5 rounded-full text-xs font-medium transition-colors',
          selectedTagIds.includes(tag.id)
            ? 'text-white'
            : 'opacity-60 hover:opacity-80'
        ]"
        :style="{
          backgroundColor: selectedTagIds.includes(tag.id) ? tag.color : 'rgb(55, 65, 81)',
          borderColor: tag.color,
          borderWidth: '1px',
          borderStyle: 'solid'
        }"
      >
        {{ tag.name }}
      </button>

      <!-- Untagged Filter -->
      <button
        @click="toggleUntagged"
        :class="[
          'px-3 py-1.5 rounded-full text-xs font-medium transition-colors border border-gray-600',
          showUntagged
            ? 'bg-gray-600 text-white'
            : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
        ]"
      >
        Untagged
      </button>
    </div>

    <!-- Filter Mode Toggle (AND/OR) -->
    <div v-if="selectedTagIds.length > 1" class="mt-2 flex items-center gap-2">
      <span class="text-xs text-gray-400">Match:</span>
      <button
        @click="filterMode = 'any'"
        :class="[
          'px-2 py-1 rounded text-xs font-medium transition-colors',
          filterMode === 'any'
            ? 'bg-blue-600 text-white'
            : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
        ]"
      >
        Any tag
      </button>
      <button
        @click="filterMode = 'all'"
        :class="[
          'px-2 py-1 rounded text-xs font-medium transition-colors',
          filterMode === 'all'
            ? 'bg-blue-600 text-white'
            : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
        ]"
      >
        All tags
      </button>
    </div>

    <!-- Active Filters Summary -->
    <div v-if="selectedTagIds.length > 0 || showUntagged" class="mt-2 text-xs text-gray-400">
      Showing comments with
      <span v-if="selectedTagIds.length > 0">
        <span v-if="filterMode === 'any'">any of</span>
        <span v-else>all of</span>
        {{ selectedTagIds.length }} tag{{ selectedTagIds.length > 1 ? 's' : '' }}
      </span>
      <span v-if="selectedTagIds.length > 0 && showUntagged"> or </span>
      <span v-if="showUntagged">untagged</span>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useFlaskStore } from '../../stores/flask'

const emit = defineEmits(['filterChange'])

const flaskStore = useFlaskStore()

// State
const selectedTagIds = ref([])
const showUntagged = ref(false)
const filterMode = ref('any') // 'any' or 'all'

// Methods
function toggleTag(tagId) {
  const index = selectedTagIds.value.indexOf(tagId)
  if (index > -1) {
    selectedTagIds.value.splice(index, 1)
  } else {
    selectedTagIds.value.push(tagId)
  }
  emitFilter()
}

function toggleUntagged() {
  showUntagged.value = !showUntagged.value
  emitFilter()
}

function clearFilters() {
  selectedTagIds.value = []
  showUntagged.value = false
  filterMode.value = 'any'
  emitFilter()
}

function emitFilter() {
  emit('filterChange', {
    tagIds: selectedTagIds.value,
    showUntagged: showUntagged.value,
    mode: filterMode.value
  })
}

// Watch filter mode changes
watch(filterMode, () => {
  if (selectedTagIds.value.length > 0) {
    emitFilter()
  }
})
</script>

<style scoped>
.tag-filter {
  /* Additional styles if needed */
}
</style>
