<template>
  <!-- Flask.do Style Tag Manager -->
  <div class="tag-manager-flask animate-fade-in">
    <!-- Header with gradient accent -->
    <div class="flex items-center justify-between mb-6">
      <div>
        <h3 class="text-xl font-bold text-white mb-1">Tags</h3>
        <p class="text-sm text-gray-400">Organize your comments with custom tags</p>
      </div>
      <button
        @click="showCreateForm = !showCreateForm"
        class="flask-btn-primary flex items-center gap-2 hover-glow-blue"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        New Tag
      </button>
    </div>

    <!-- Create Tag Form - Flask.do Style -->
    <div
      v-if="showCreateForm"
      class="mb-6 flask-card animate-fade-in-scale"
    >
      <div class="p-6">
        <h4 class="text-base font-semibold text-white mb-4 flex items-center gap-2">
          <svg class="w-5 h-5 text-flask-blue" fill="currentColor" viewBox="0 0 20 20">
            <path d="M17.414 2.586a2 2 0 00-2.828 0L7 10.172V13h2.828l7.586-7.586a2 2 0 000-2.828z"/>
            <path fill-rule="evenodd" d="M2 6a2 2 0 012-2h4a1 1 0 010 2H4v10h10v-4a1 1 0 112 0v4a2 2 0 01-2 2H4a2 2 0 01-2-2V6z" clip-rule="evenodd"/>
          </svg>
          Create New Tag
        </h4>

        <div class="space-y-4">
          <!-- Tag Name -->
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Tag Name *</label>
            <input
              v-model="newTag.name"
              type="text"
              placeholder="e.g., Bug, Feature, Question, Done"
              class="flask-input"
              maxlength="100"
              @keydown.enter="createTag"
            />
          </div>

          <!-- Color Picker - Flask.do Style -->
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Color *</label>
            <div class="grid grid-cols-8 gap-2 mb-3">
              <button
                v-for="presetColor in colorPresets"
                :key="presetColor"
                @click="newTag.color = presetColor"
                class="w-full aspect-square rounded-lg transition-all duration-200 hover:scale-110"
                :class="{
                  'ring-2 ring-white ring-offset-2 ring-offset-dark-bg': newTag.color === presetColor
                }"
                :style="{ backgroundColor: presetColor }"
                :title="presetColor"
              ></button>
            </div>

            <!-- Custom Color Input -->
            <div class="flex items-center gap-2">
              <div class="relative">
                <input
                  v-model="newTag.color"
                  type="color"
                  class="absolute inset-0 opacity-0 cursor-pointer"
                />
                <div
                  class="w-12 h-12 rounded-lg border-2 border-gray-600 cursor-pointer hover:border-flask-blue transition-colors"
                  :style="{ backgroundColor: newTag.color }"
                ></div>
              </div>
              <input
                v-model="newTag.color"
                type="text"
                placeholder="#3B82F6"
                class="flex-1 flask-input text-sm"
                pattern="^#[0-9A-Fa-f]{6}$"
              />
            </div>
          </div>

          <!-- Description -->
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">
              Description
              <span class="text-gray-500 font-normal">(Optional)</span>
            </label>
            <input
              v-model="newTag.description"
              type="text"
              placeholder="Brief description of this tag..."
              class="flask-input"
              maxlength="200"
            />
          </div>

          <!-- Preview -->
          <div class="p-4 bg-dark-elevated rounded-flask border border-dark-border">
            <p class="text-xs text-gray-400 mb-2">Preview:</p>
            <span
              class="tag-pill inline-block"
              :style="{ backgroundColor: newTag.color || '#3B82F6' }"
            >
              {{ newTag.name || 'Tag Name' }}
            </span>
          </div>

          <!-- Actions -->
          <div class="flex gap-3 pt-2">
            <button
              @click="createTag"
              :disabled="!newTag.name || creating"
              class="flex-1 flask-btn-primary disabled:opacity-50 disabled:cursor-not-allowed hover-glow-blue"
            >
              <span class="flex items-center justify-center gap-2">
                <div v-if="creating" class="loading-spinner w-4 h-4"></div>
                <svg v-else class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
                </svg>
                {{ creating ? 'Creating...' : 'Create Tag' }}
              </span>
            </button>
            <button
              @click="cancelCreate"
              class="px-6 flask-btn-secondary"
            >
              Cancel
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Tags List - Empty State -->
    <div v-if="flaskStore.tags.length === 0 && !showCreateForm" class="text-center py-16 animate-fade-in">
      <div class="w-20 h-20 mx-auto mb-4 bg-dark-elevated rounded-full flex items-center justify-center">
        <svg class="w-10 h-10 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z" />
        </svg>
      </div>
      <h4 class="text-lg font-semibold text-white mb-2">No tags yet</h4>
      <p class="text-sm text-gray-400 mb-6">Create your first tag to organize comments</p>
      <button
        @click="showCreateForm = true"
        class="flask-btn-primary hover-glow-blue"
      >
        Create First Tag
      </button>
    </div>

    <!-- Tags Grid - Flask.do Style -->
    <div v-else-if="flaskStore.tags.length > 0" class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <div
        v-for="tag in flaskStore.tags"
        :key="tag.id"
        class="flask-card group animate-fade-in"
      >
        <!-- Edit Mode -->
        <div v-if="editingTagId === tag.id" class="p-5 space-y-4">
          <div>
            <label class="block text-xs font-medium text-gray-400 mb-2">Tag Name</label>
            <input
              v-model="editForm.name"
              type="text"
              class="flask-input"
            />
          </div>

          <!-- Color Grid for Edit -->
          <div>
            <label class="block text-xs font-medium text-gray-400 mb-2">Color</label>
            <div class="grid grid-cols-8 gap-1.5 mb-2">
              <button
                v-for="presetColor in colorPresets"
                :key="presetColor"
                @click="editForm.color = presetColor"
                class="w-full aspect-square rounded transition-all duration-200"
                :class="{
                  'ring-2 ring-white': editForm.color === presetColor
                }"
                :style="{ backgroundColor: presetColor }"
              ></button>
            </div>
            <div class="flex items-center gap-2">
              <div class="relative">
                <input
                  v-model="editForm.color"
                  type="color"
                  class="absolute inset-0 opacity-0 cursor-pointer"
                />
                <div
                  class="w-10 h-10 rounded border-2 border-gray-600 cursor-pointer"
                  :style="{ backgroundColor: editForm.color }"
                ></div>
              </div>
              <input
                v-model="editForm.color"
                type="text"
                class="flex-1 flask-input text-sm"
              />
            </div>
          </div>

          <div>
            <label class="block text-xs font-medium text-gray-400 mb-2">Description</label>
            <input
              v-model="editForm.description"
              type="text"
              class="flask-input"
            />
          </div>

          <div class="flex gap-2 pt-2">
            <button
              @click="saveEdit(tag.id)"
              :disabled="!editForm.name || updating"
              class="flex-1 px-4 py-2 bg-flask-green hover:bg-green-600 disabled:opacity-50 text-white rounded-lg font-medium transition-all shadow-flask-sm hover:shadow-flask-md"
            >
              {{ updating ? 'Saving...' : 'Save' }}
            </button>
            <button
              @click="cancelEdit"
              class="px-4 py-2 flask-btn-secondary"
            >
              Cancel
            </button>
          </div>
        </div>

        <!-- View Mode -->
        <div v-else class="p-5">
          <div class="flex items-start justify-between mb-3">
            <div class="flex items-center gap-3 flex-1">
              <div
                class="w-10 h-10 rounded-lg flex-shrink-0 shadow-flask-sm"
                :style="{ backgroundColor: tag.color }"
              ></div>
              <div class="flex-1 min-w-0">
                <div class="text-base font-semibold text-white mb-0.5">{{ tag.name }}</div>
                <div v-if="tag.description" class="text-xs text-gray-400 line-clamp-2">
                  {{ tag.description }}
                </div>
              </div>
            </div>

            <!-- Actions -->
            <div class="flex items-center gap-1 opacity-0 group-hover:opacity-100 transition-opacity">
              <button
                @click="startEdit(tag)"
                class="p-2 hover:bg-dark-elevated rounded-lg text-gray-400 hover:text-flask-blue transition-colors"
                title="Edit tag"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                </svg>
              </button>
              <button
                @click="confirmDelete(tag)"
                class="p-2 hover:bg-red-600/10 rounded-lg text-gray-400 hover:text-red-400 transition-colors"
                title="Delete tag"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                </svg>
              </button>
            </div>
          </div>

          <!-- Tag Usage Stats -->
          <div class="flex items-center gap-4 pt-3 border-t border-dark-border text-xs text-gray-500">
            <div class="flex items-center gap-1">
              <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M18 13V5a2 2 0 00-2-2H4a2 2 0 00-2 2v8a2 2 0 002 2h3l3 3 3-3h3a2 2 0 002-2zM5 7a1 1 0 011-1h8a1 1 0 110 2H6a1 1 0 01-1-1zm1 3a1 1 0 100 2h3a1 1 0 100-2H6z" clip-rule="evenodd"/>
              </svg>
              <span>0 comments</span>
            </div>
            <div class="flex items-center gap-1">
              <div class="w-2 h-2 rounded-full" :style="{ backgroundColor: tag.color }"></div>
              <span>{{ tag.color }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Delete Confirmation Modal - Flask.do Style -->
    <div
      v-if="tagToDelete"
      class="modal-backdrop"
      @click.self="tagToDelete = null"
    >
      <div class="modal-content animate-fade-in-scale">
        <div class="mb-6">
          <div class="w-12 h-12 bg-red-600/10 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg class="w-6 h-6 text-red-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
            </svg>
          </div>
          <h3 class="text-xl font-bold text-white text-center mb-2">Delete Tag?</h3>
          <p class="text-gray-300 text-sm text-center">
            Are you sure you want to delete
            <span
              class="tag-pill mx-1"
              :style="{ backgroundColor: tagToDelete.color }"
            >
              {{ tagToDelete.name }}
            </span>
            ?
          </p>
          <p class="text-gray-500 text-xs text-center mt-2">
            This will remove it from all comments.
          </p>
        </div>

        <div class="flex gap-3">
          <button
            @click="tagToDelete = null"
            class="flex-1 flask-btn-secondary"
          >
            Cancel
          </button>
          <button
            @click="deleteTag"
            :disabled="deleting"
            class="flex-1 px-6 py-2.5 bg-red-600 hover:bg-red-700 disabled:opacity-50 text-white rounded-lg font-semibold transition-all shadow-flask-md hover:shadow-flask-lg"
          >
            <span class="flex items-center justify-center gap-2">
              <div v-if="deleting" class="loading-spinner w-4 h-4"></div>
              {{ deleting ? 'Deleting...' : 'Delete Tag' }}
            </span>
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

// Flask.do color presets
const colorPresets = [
  '#3B82F6', // Blue
  '#8B5CF6', // Purple
  '#EC4899', // Pink
  '#F97316', // Orange
  '#EF4444', // Red
  '#10B981', // Green
  '#14B8A6', // Teal
  '#F59E0B', // Amber
  '#6366F1', // Indigo
  '#A855F7', // Purple 2
  '#F43F5E', // Rose
  '#84CC16', // Lime
  '#06B6D4', // Cyan
  '#EAB308', // Yellow
  '#8B5CF6', // Violet
  '#64748B', // Slate
]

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
/* Component-specific styles if needed */
</style>
