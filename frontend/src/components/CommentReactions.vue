<template>
  <div class="comment-reactions flex items-center gap-2 mt-2">
    <!-- Display existing reactions -->
    <button
      v-for="reaction in reactions"
      :key="reaction.emoji"
      @click="toggleReaction(reaction.emoji)"
      :class="[
        'reaction-button px-2 py-1 rounded-full text-sm transition-all flex items-center gap-1',
        hasUserReacted(reaction)
          ? 'bg-blue-600 text-white'
          : 'bg-gray-600 text-gray-300 hover:bg-gray-500'
      ]"
      :title="getReactionTooltip(reaction)"
    >
      <span>{{ reaction.emoji }}</span>
      <span class="text-xs font-medium">{{ reaction.count }}</span>
    </button>

    <!-- Add reaction button -->
    <div class="relative">
      <button
        @click="showPicker = !showPicker"
        class="px-2 py-1 rounded-full text-gray-400 hover:text-white hover:bg-gray-600 transition-all"
        title="Add reaction"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.828 14.828a4 4 0 01-5.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
      </button>

      <!-- Emoji Picker Dropdown -->
      <div
        v-if="showPicker"
        v-click-outside="closePicker"
        class="absolute bottom-full left-0 mb-2 bg-gray-800 border border-gray-600 rounded-lg shadow-lg p-2 z-10 flex gap-1"
      >
        <button
          v-for="emoji in availableEmojis"
          :key="emoji"
          @click="addReaction(emoji)"
          class="text-2xl hover:scale-125 transition-transform p-1"
        >
          {{ emoji }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useFlaskStore } from '../stores/flask'
import { useAuthStore } from '../stores/auth'

const props = defineProps({
  commentId: {
    type: Number,
    required: true
  },
  reactions: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['reaction-added', 'reaction-removed'])

const flaskStore = useFlaskStore()
const authStore = useAuthStore()
const showPicker = ref(false)

const availableEmojis = ['👍', '❤️', '😂', '🎉', '🚀', '👀', '💯', '🔥']

function hasUserReacted(reaction) {
  return reaction.users.some(user => user.id === authStore.user?.id)
}

function getReactionTooltip(reaction) {
  const userNames = reaction.users.map(u => u.display_name).join(', ')
  return userNames
}

async function toggleReaction(emoji) {
  try {
    await flaskStore.addReaction(props.commentId, emoji)
    emit('reaction-added', emoji)
  } catch (error) {
    console.error('Failed to toggle reaction:', error)
  }
}

async function addReaction(emoji) {
  showPicker.value = false
  await toggleReaction(emoji)
}

function closePicker() {
  showPicker.value = false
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
.reaction-button {
  cursor: pointer;
}
</style>
