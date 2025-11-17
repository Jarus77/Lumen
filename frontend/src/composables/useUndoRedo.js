import { reactive, computed } from 'vue'

// Global undo/redo state
const historyState = reactive({
  undoStack: [],
  redoStack: [],
  maxStackSize: 50
})

export function useUndoRedo() {
  const canUndo = computed(() => historyState.undoStack.length > 0)
  const canRedo = computed(() => historyState.redoStack.length > 0)

  function addAction(action) {
    // Add to undo stack
    historyState.undoStack.push(action)

    // Clear redo stack when new action is performed
    historyState.redoStack = []

    // Limit stack size
    if (historyState.undoStack.length > historyState.maxStackSize) {
      historyState.undoStack.shift()
    }

    console.log('📝 Action added to history:', {
      type: action.type,
      undoStackSize: historyState.undoStack.length,
      redoStackSize: historyState.redoStack.length
    })
  }

  async function undo() {
    if (!canUndo.value) return

    const action = historyState.undoStack.pop()

    try {
      // Execute undo
      await action.undo()

      // Add to redo stack
      historyState.redoStack.push(action)

      console.log('⏪ Undo executed:', action.type)
      return { success: true, action }
    } catch (error) {
      console.error('❌ Undo failed:', error)
      // Put action back if undo failed
      historyState.undoStack.push(action)
      return { success: false, error }
    }
  }

  async function redo() {
    if (!canRedo.value) return

    const action = historyState.redoStack.pop()

    try {
      // Execute redo
      await action.redo()

      // Add back to undo stack
      historyState.undoStack.push(action)

      console.log('⏩ Redo executed:', action.type)
      return { success: true, action }
    } catch (error) {
      console.error('❌ Redo failed:', error)
      // Put action back if redo failed
      historyState.redoStack.push(action)
      return { success: false, error }
    }
  }

  function clear() {
    historyState.undoStack = []
    historyState.redoStack = []
  }

  function getUndoStack() {
    return [...historyState.undoStack]
  }

  function getRedoStack() {
    return [...historyState.redoStack]
  }

  return {
    canUndo,
    canRedo,
    addAction,
    undo,
    redo,
    clear,
    getUndoStack,
    getRedoStack
  }
}

// Action factory functions for common operations
export function createCommentAction(type, flaskStore, commentData, commentId = null) {
  const truncate = (text) => text.length > 30 ? text.substr(0, 30) + '...' : text

  switch (type) {
    case 'create':
      return {
        type: 'CREATE_COMMENT',
        description: 'Create comment: ' + truncate(commentData.text),
        undo: async () => {
          await flaskStore.deleteComment(commentData.id)
        },
        redo: async () => {
          await flaskStore.createComment(commentData.flaskId, commentData)
        },
        data: commentData
      }

    case 'delete':
      return {
        type: 'DELETE_COMMENT',
        description: 'Delete comment: ' + truncate(commentData.text),
        undo: async () => {
          await flaskStore.createComment(commentData.flaskId, commentData)
        },
        redo: async () => {
          await flaskStore.deleteComment(commentData.id)
        },
        data: commentData
      }

    case 'edit':
      return {
        type: 'EDIT_COMMENT',
        description: 'Edit comment',
        undo: async () => {
          await flaskStore.updateComment(commentId, { text: commentData.oldText })
        },
        redo: async () => {
          await flaskStore.updateComment(commentId, { text: commentData.newText })
        },
        data: commentData
      }

    default:
      throw new Error('Unknown comment action type: ' + type)
  }
}

export function createTagAction(type, flaskStore, tagData) {
  switch (type) {
    case 'create':
      return {
        type: 'CREATE_TAG',
        description: 'Create tag: ' + tagData.name,
        undo: async () => {
          await flaskStore.deleteTag(tagData.id)
        },
        redo: async () => {
          await flaskStore.createTag(tagData.flaskId, { name: tagData.name, color: tagData.color })
        },
        data: tagData
      }

    case 'delete':
      return {
        type: 'DELETE_TAG',
        description: 'Delete tag: ' + tagData.name,
        undo: async () => {
          await flaskStore.createTag(tagData.flaskId, { name: tagData.name, color: tagData.color })
        },
        redo: async () => {
          await flaskStore.deleteTag(tagData.id)
        },
        data: tagData
      }

    case 'assign':
      return {
        type: 'ASSIGN_TAG',
        description: 'Assign tag to comment',
        undo: async () => {
          await flaskStore.unassignTagFromComment(tagData.commentId, tagData.tagId)
        },
        redo: async () => {
          await flaskStore.assignTagToComment(tagData.commentId, tagData.tagId)
        },
        data: tagData
      }

    default:
      throw new Error('Unknown tag action type: ' + type)
  }
}
