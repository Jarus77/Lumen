<template>
  <div class="tag-manager">
    <!-- Header -->
    <div class="flex items-center justify-between mb-4">
      <h3 class="text-lg font-semibold text-white">Manage Tags</h3>
      <button
        @click="showCreateForm = !showCreateForm"
        class="px-3 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg text-sm flex items-center gap-2 transition-colors"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        New Tag
      </button>
    </div>

    <!-- Create Tag Form -->
    <div
      v-if="showCreateForm"
      class="mb-4 p-4 bg-gray-750 rounded-lg border border-gray-600"
    >
      <h4 class="text-sm font-semibold text-white mb-3">Create New Tag</h4>
      <div class="space-y-3">
        <div>
          <label class="block text-xs text-gray-300 mb-1">Tag Name</label>
          <input
            v-model="newTag.name"
            type="text"
            placeholder="e.g., Bug, Feature, Question"
            class="w-full px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm"
            maxlength="100"
          />
        </div>
        <div>
          <label class="block text-xs text-gray-300 mb-1">Color</label>
          <div class="flex items-center gap-2">
            <input
              v-model="newTag.color"
              type="color"
              class="w-12 h-10 rounded border border-gray-600 cursor-pointer bg-gray-700"
            />
            <input
              v-model="newTag.color"
              type="text"
              placeholder="#3B82F6"
              class="flex-1 px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm"
            />
          </div>
        </div>
        <div>
          <label class="block text-xs text-gray-300 mb-1">Description (Optional)</label>
          <input
            v-model="newTag.description"
            type="text"
            placeholder="Brief description of this tag"
            class="w-full px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm"
            maxlength="200"
          />
        </div>
        <div class="flex gap-2">
          <button
            @click="createTag"
            :disabled="!newTag.name || creating"
            class="px-4 py-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 disabled:cursor-not-allowed text-white rounded text-sm transition-colors"
          >
            {{ creating ? 'Creating...' : 'Create Tag' }}
          </button>
          <button
            @click="cancelCreate"
            class="px-4 py-2 bg-gray-600 hover:bg-gray-700 text-white rounded text-sm transition-colors"
          >
            Cancel
          </button>
        </div>
      </div>
    </div>

    <!-- Tags List -->
    <div v-if="flaskStore.tags.length === 0" class="text-center py-8 text-gray-400">
      <svg class="w-12 h-12 mx-auto mb-3 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z" />
      </svg>
      <p class="text-sm">No tags yet. Create your first tag to organize comments.</p>
    </div>

    <div v-else class="space-y-2">
      <div
        v-for="tag in flaskStore.tags"
        :key="tag.id"
        class="p-3 bg-gray-750 rounded-lg border border-gray-600 hover:border-gray-500 transition-colors"
      >
        <!-- Edit Mode -->
        <div v-if="editingTagId === tag.id" class="space-y-3">
          <div>
            <label class="block text-xs text-gray-300 mb-1">Tag Name</label>
            <input
              v-model="editForm.name"
              type="text"
              class="w-full px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm"
            />
          </div>
          <div>
            <label class="block text-xs text-gray-300 mb-1">Color</label>
            <div class="flex items-center gap-2">
              <input
                v-model="editForm.color"
                type="color"
                class="w-12 h-10 rounded border border-gray-600 cursor-pointer bg-gray-700"
              />
              <input
                v-model="editForm.color"
                type="text"
                class="flex-1 px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm"
              />
            </div>
          </div>
          <div>
            <label class="block text-xs text-gray-300 mb-1">Description</label>
            <input
              v-model="editForm.description"
              type="text"
              class="w-full px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm"
            />
          </div>
          <div class="flex gap-2">
            <button
              @click="saveEdit(tag.id)"
              :disabled="!editForm.name || updating"
              class="px-3 py-1.5 bg-green-600 hover:bg-green-700 disabled:bg-gray-600 text-white rounded text-sm transition-colors"
            >
              {{ updating ? 'Saving...' : 'Save' }}
            </button>
            <button
              @click="cancelEdit"
              class="px-3 py-1.5 bg-gray-600 hover:bg-gray-700 text-white rounded text-sm transition-colors"
            >
              Cancel
            </button>
          </div>
        </div>

        <!-- View Mode -->
        <div v-else class="flex items-center justify-between">
          <div class="flex items-center gap-3 flex-1">
            <div
              class="w-4 h-4 rounded"
              :style="{ backgroundColor: tag.color }"
            ></div>
            <div class="flex-1">
              <div class="text-sm font-medium text-white">{{ tag.name }}</div>
              <div v-if="tag.description" class="text-xs text-gray-400 mt-0.5">
                {{ tag.description }}
              </div>
            </div>
          </div>
          <div class="flex items-center gap-2">
            <button
              @click="startEdit(tag)"
              class="p-1.5 hover:bg-gray-600 rounded text-gray-300 hover:text-white transition-colors"
              title="Edit tag"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
            </button>
            <button
              @click="confirmDelete(tag)"
              class="p-1.5 hover:bg-red-600 rounded text-gray-300 hover:text-white transition-colors"
              title="Delete tag"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Delete Confirmation Modal -->
    <div
      v-if="tagToDelete"
      class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50"
      @click.self="tagToDelete = null"
    >
      <div class="bg-gray-800 rounded-lg p-6 max-w-md w-full mx-4 border border-gray-700">
        <h3 class="text-lg font-semibold text-white mb-2">Delete Tag?</h3>
        <p class="text-gray-300 text-sm mb-4">
          Are you sure you want to delete the tag "<span class="font-semibold">{{ tagToDelete.name }}</span>"?
          This will remove it from all comments.
        </p>
        <div class="flex gap-3 justify-end">
          <button
            @click="tagToDelete = null"
            class="px-4 py-2 bg-gray-600 hover:bg-gray-700 text-white rounded text-sm transition-colors"
          >
            Cancel
          </button>
          <button
            @click="deleteTag"
            :disabled="deleting"
            class="px-4 py-2 bg-red-600 hover:bg-red-700 disabled:bg-gray-600 text-white rounded text-sm transition-colors"
          >
            {{ deleting ? 'Deleting...' : 'Delete Tag' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useFlaskStore } from '../../stores/flask'

const props = defineProps({
  flaskId: {
    type: Number,
    required: true
  }
})

const flaskStore = useFlaskStore()

// State
const showCreateForm = ref(false)
const newTag = ref({
  name: '',
  color: '#3B82F6',
  description: ''
})

const editingTagId = ref(null)
const editForm = ref({
  name: '',
  color: '',
  description: ''
})

const tagToDelete = ref(null)
const creating = ref(false)
const updating = ref(false)
const deleting = ref(false)

// Methods
async function createTag() {
  if (!newTag.value.name) return

  creating.value = true
  try {
    await flaskStore.createTag(props.flaskId, {
      name: newTag.value.name,
      color: newTag.value.color,
      description: newTag.value.description
    })

    // Reset form
    cancelCreate()
  } catch (error) {
    console.error('Failed to create tag:', error)
    alert('Failed to create tag. Please try again.')
  } finally {
    creating.value = false
  }
}

function cancelCreate() {
  showCreateForm.value = false
  newTag.value = {
    name: '',
    color: '#3B82F6',
    description: ''
  }
}

function startEdit(tag) {
  editingTagId.value = tag.id
  editForm.value = {
    name: tag.name,
    color: tag.color,
    description: tag.description || ''
  }
}

async function saveEdit(tagId) {
  if (!editForm.value.name) return

  updating.value = true
  try {
    await flaskStore.updateTag(tagId, {
      name: editForm.value.name,
      color: editForm.value.color,
      description: editForm.value.description
    })

    cancelEdit()
  } catch (error) {
    console.error('Failed to update tag:', error)
    alert('Failed to update tag. Please try again.')
  } finally {
    updating.value = false
  }
}

function cancelEdit() {
  editingTagId.value = null
  editForm.value = {
    name: '',
    color: '',
    description: ''
  }
}

function confirmDelete(tag) {
  tagToDelete.value = tag
}

async function deleteTag() {
  if (!tagToDelete.value) return

  deleting.value = true
  try {
    await flaskStore.deleteTag(tagToDelete.value.id)
    tagToDelete.value = null
  } catch (error) {
    console.error('Failed to delete tag:', error)
    alert('Failed to delete tag. Please try again.')
  } finally {
    deleting.value = false
  }
}
</script>

<style scoped>
.tag-manager {
  /* Additional styles if needed */
}
</style>
