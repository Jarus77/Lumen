<template>
  <div class="canvas-annotation-container">
    <!-- Canvas Tools -->
    <div class="canvas-toolbar bg-gray-800 border-b border-gray-700 p-3 flex items-center gap-3">
      <!-- Tool Selection -->
      <div class="flex items-center gap-2 border-r border-gray-600 pr-3">
        <button
          v-for="tool in tools"
          :key="tool.name"
          @click="selectTool(tool.name)"
          :class="[
            'p-2 rounded-lg transition',
            activeTool === tool.name
              ? 'bg-blue-600 text-white'
              : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
          ]"
          :title="tool.label"
        >
          <component :is="tool.icon" class="w-5 h-5" />
        </button>
      </div>

      <!-- Drawing Options -->
      <div v-if="activeTool !== 'select'" class="flex items-center gap-3 border-r border-gray-600 pr-3">
        <!-- Color Picker -->
        <div class="flex items-center gap-2">
          <span class="text-gray-400 text-sm">Color:</span>
          <input
            type="color"
            v-model="drawingColor"
            class="w-8 h-8 rounded cursor-pointer"
          />
        </div>

        <!-- Stroke Width -->
        <div v-if="['pen', 'line', 'arrow'].includes(activeTool)" class="flex items-center gap-2">
          <span class="text-gray-400 text-sm">Width:</span>
          <input
            type="range"
            v-model="strokeWidth"
            min="1"
            max="10"
            class="w-20"
          />
          <span class="text-gray-300 text-sm">{{ strokeWidth }}</span>
        </div>

        <!-- Font Size -->
        <div v-if="activeTool === 'text'" class="flex items-center gap-2">
          <span class="text-gray-400 text-sm">Size:</span>
          <input
            type="range"
            v-model="fontSize"
            min="12"
            max="72"
            class="w-20"
          />
          <span class="text-gray-300 text-sm">{{ fontSize }}px</span>
        </div>
      </div>

      <!-- Actions -->
      <div class="flex items-center gap-2">
        <button
          @click="undo"
          :disabled="!canUndo"
          class="px-3 py-2 bg-gray-700 hover:bg-gray-600 disabled:bg-gray-800 disabled:text-gray-600 text-white rounded-lg transition text-sm"
        >
          Undo
        </button>
        <button
          @click="redo"
          :disabled="!canRedo"
          class="px-3 py-2 bg-gray-700 hover:bg-gray-600 disabled:bg-gray-800 disabled:text-gray-600 text-white rounded-lg transition text-sm"
        >
          Redo
        </button>
        <button
          @click="clearCanvas"
          class="px-3 py-2 bg-red-600 hover:bg-red-700 text-white rounded-lg transition text-sm"
        >
          Clear All
        </button>
        <button
          @click="saveAnnotations"
          class="px-3 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition text-sm font-medium"
        >
          Save
        </button>
      </div>

      <!-- Timestamp Badge -->
      <div class="ml-auto flex items-center gap-2 px-3 py-2 bg-blue-900 rounded-lg">
        <svg class="w-4 h-4 text-blue-400" fill="currentColor" viewBox="0 0 20 20">
          <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
        </svg>
        <span class="text-white font-semibold text-sm">{{ formatTimestamp(currentTimestamp) }}</span>
      </div>
    </div>

    <!-- Canvas Area -->
    <div class="canvas-wrapper relative bg-black" ref="canvasWrapper">
      <canvas ref="canvasElement" id="annotation-canvas"></canvas>

      <!-- Loading Overlay -->
      <div v-if="loading" class="absolute inset-0 flex items-center justify-center bg-black bg-opacity-75">
        <div class="text-center">
          <div class="inline-block animate-spin rounded-full h-8 w-8 border-t-2 border-b-2 border-blue-500 mb-2"></div>
          <p class="text-white text-sm">{{ loadingMessage }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch, computed } from 'vue'
import * as fabric from 'fabric'
import { useFlaskStore } from '../../stores/flask'

const props = defineProps({
  timestamp: {
    type: Number,
    required: true
  },
  flaskId: {
    type: Number,
    required: true
  },
  videoWidth: {
    type: Number,
    default: 1920
  },
  videoHeight: {
    type: Number,
    default: 1080
  }
})

const emit = defineEmits(['save', 'close'])
const flaskStore = useFlaskStore()

// Refs
const canvasElement = ref(null)
const canvasWrapper = ref(null)
let canvas = null

// State
const activeTool = ref('select')
const drawingColor = ref('#FF0000')
const strokeWidth = ref(3)
const fontSize = ref(24)
const loading = ref(false)
const loadingMessage = ref('Loading...')
const currentTimestamp = ref(props.timestamp)
const history = ref([])
const historyStep = ref(-1)

// Tools configuration
const tools = [
  { name: 'select', label: 'Select', icon: 'SelectIcon' },
  { name: 'pen', label: 'Pen', icon: 'PenIcon' },
  { name: 'line', label: 'Line', icon: 'LineIcon' },
  { name: 'arrow', label: 'Arrow', icon: 'ArrowIcon' },
  { name: 'rectangle', label: 'Rectangle', icon: 'RectangleIcon' },
  { name: 'circle', label: 'Circle', icon: 'CircleIcon' },
  { name: 'text', label: 'Text', icon: 'TextIcon' },
  { name: 'sticky', label: 'Sticky Note', icon: 'StickyIcon' }
]

const canUndo = computed(() => historyStep.value > 0)
const canRedo = computed(() => historyStep.value < history.value.length - 1)

onMounted(() => {
  initializeCanvas()
  loadAnnotations()
})

onUnmounted(() => {
  if (canvas) {
    canvas.dispose()
  }
})

watch(() => props.timestamp, (newTimestamp) => {
  currentTimestamp.value = newTimestamp
})

function initializeCanvas() {
  if (!canvasElement.value) return

  const wrapper = canvasWrapper.value
  const width = wrapper.clientWidth
  const height = wrapper.clientHeight

  canvas = new fabric.Canvas(canvasElement.value, {
    width: width,
    height: height,
    backgroundColor: 'transparent',
    selection: activeTool.value === 'select'
  })

  // Set up event listeners
  canvas.on('object:added', saveState)
  canvas.on('object:modified', saveState)
  canvas.on('object:removed', saveState)

  canvas.on('mouse:down', handleMouseDown)
  canvas.on('mouse:move', handleMouseMove)
  canvas.on('mouse:up', handleMouseUp)

  // Initial state
  saveState()
}

let isDrawing = false
let currentShape = null

function handleMouseDown(event) {
  if (activeTool.value === 'select') return

  isDrawing = true
  const pointer = canvas.getPointer(event.e)

  if (activeTool.value === 'pen') {
    canvas.isDrawingMode = true
    canvas.freeDrawingBrush.color = drawingColor.value
    canvas.freeDrawingBrush.width = parseInt(strokeWidth.value)
  } else if (activeTool.value === 'text') {
    addText(pointer.x, pointer.y)
  } else if (activeTool.value === 'sticky') {
    addStickyNote(pointer.x, pointer.y)
  } else {
    startShape(pointer.x, pointer.y)
  }
}

function handleMouseMove(event) {
  if (!isDrawing || !currentShape) return

  const pointer = canvas.getPointer(event.e)
  updateShape(pointer.x, pointer.y)
}

function handleMouseUp() {
  if (activeTool.value === 'pen') {
    canvas.isDrawingMode = false
  }

  isDrawing = false
  currentShape = null
}

function startShape(x, y) {
  const commonProps = {
    left: x,
    top: y,
    fill: 'transparent',
    stroke: drawingColor.value,
    strokeWidth: parseInt(strokeWidth.value)
  }

  if (activeTool.value === 'line' || activeTool.value === 'arrow') {
    currentShape = new fabric.Line([x, y, x, y], {
      ...commonProps
    })
  } else if (activeTool.value === 'rectangle') {
    currentShape = new fabric.Rect({
      ...commonProps,
      width: 0,
      height: 0
    })
  } else if (activeTool.value === 'circle') {
    currentShape = new fabric.Circle({
      ...commonProps,
      radius: 0
    })
  }

  if (currentShape) {
    canvas.add(currentShape)
  }
}

function updateShape(x, y) {
  if (!currentShape) return

  if (activeTool.value === 'line' || activeTool.value === 'arrow') {
    currentShape.set({ x2: x, y2: y })

    if (activeTool.value === 'arrow') {
      // Add arrowhead
      const angle = Math.atan2(y - currentShape.y1, x - currentShape.x1)
      const headlen = 15

      // Remove old arrowhead if exists
      const objects = canvas.getObjects()
      const arrowheads = objects.filter(obj => obj.arrowheadFor === currentShape)
      arrowheads.forEach(ah => canvas.remove(ah))

      // Add new arrowhead
      const arrowhead = new fabric.Triangle({
        left: x,
        top: y,
        angle: (angle * 180 / Math.PI) + 90,
        width: headlen,
        height: headlen,
        fill: drawingColor.value,
        arrowheadFor: currentShape
      })
      canvas.add(arrowhead)
    }
  } else if (activeTool.value === 'rectangle') {
    const width = x - currentShape.left
    const height = y - currentShape.top
    currentShape.set({ width: Math.abs(width), height: Math.abs(height) })
    if (width < 0) currentShape.set({ left: x })
    if (height < 0) currentShape.set({ top: y })
  } else if (activeTool.value === 'circle') {
    const radius = Math.sqrt(Math.pow(x - currentShape.left, 2) + Math.pow(y - currentShape.top, 2))
    currentShape.set({ radius: radius })
  }

  canvas.renderAll()
}

function addText(x, y) {
  const text = new fabric.IText('Click to edit', {
    left: x,
    top: y,
    fontSize: parseInt(fontSize.value),
    fill: drawingColor.value,
    fontFamily: 'Arial'
  })
  canvas.add(text)
  canvas.setActiveObject(text)
  text.enterEditing()
}

function addStickyNote(x, y) {
  const group = new fabric.Group([], {
    left: x,
    top: y
  })

  const rect = new fabric.Rect({
    width: 200,
    height: 150,
    fill: '#FFEB3B',
    stroke: '#FBC02D',
    strokeWidth: 2,
    rx: 5,
    ry: 5
  })

  const text = new fabric.IText('Click to edit note...', {
    left: 10,
    top: 10,
    fontSize: 14,
    fill: '#000000',
    fontFamily: 'Arial',
    width: 180
  })

  group.addWithUpdate(rect)
  group.addWithUpdate(text)
  canvas.add(group)
}

function selectTool(toolName) {
  activeTool.value = toolName
  canvas.isDrawingMode = false
  canvas.selection = toolName === 'select'

  if (toolName === 'select') {
    canvas.defaultCursor = 'default'
  } else {
    canvas.defaultCursor = 'crosshair'
  }
}

function saveState() {
  const json = canvas.toJSON()

  // Remove future states if we're not at the end
  if (historyStep.value < history.value.length - 1) {
    history.value = history.value.slice(0, historyStep.value + 1)
  }

  history.value.push(json)
  historyStep.value = history.value.length - 1

  // Limit history to 50 states
  if (history.value.length > 50) {
    history.value.shift()
    historyStep.value--
  }
}

function undo() {
  if (!canUndo.value) return

  historyStep.value--
  const state = history.value[historyStep.value]
  canvas.loadFromJSON(state, () => {
    canvas.renderAll()
  })
}

function redo() {
  if (!canRedo.value) return

  historyStep.value++
  const state = history.value[historyStep.value]
  canvas.loadFromJSON(state, () => {
    canvas.renderAll()
  })
}

function clearCanvas() {
  if (confirm('Clear all annotations?')) {
    canvas.clear()
    canvas.backgroundColor = 'transparent'
    saveState()
  }
}

async function saveAnnotations() {
  loading.value = true
  loadingMessage.value = 'Saving annotations...'

  try {
    const json = canvas.toJSON()

    // Save to backend
    await flaskStore.saveCanvasBatch(props.flaskId, currentTimestamp.value, json)

    // Emit success event
    emit('save', {
      timestamp: currentTimestamp.value,
      canvasData: json
    })

    alert('Canvas saved successfully!')
  } catch (error) {
    console.error('Error saving annotations:', error)
    alert('Failed to save annotations: ' + (error.message || 'Unknown error'))
  } finally {
    loading.value = false
  }
}

async function loadAnnotations() {
  loading.value = true
  loadingMessage.value = 'Loading annotations...'

  try {
    // Fetch canvas elements at this timestamp
    const elements = await flaskStore.fetchCanvasElements(props.flaskId, currentTimestamp.value)

    if (elements && elements.length > 0) {
      // Find the canvas_state element (contains full Fabric.js JSON)
      const canvasState = elements.find(el => el.element_type === 'canvas_state')

      if (canvasState && canvasState.content) {
        canvas.loadFromJSON(canvasState.content, () => {
          canvas.renderAll()
          console.log('Canvas loaded successfully')
        })
      }
    } else {
      console.log('No canvas annotations at this timestamp')
    }
  } catch (error) {
    console.error('Error loading annotations:', error)
  } finally {
    loading.value = false
  }
}

function formatTimestamp(seconds) {
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

// Icon components (simplified)
const SelectIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 15l-2 5L9 9l11 4-5 2zm0 0l5 5M7.188 2.239l.777 2.897M5.136 7.965l-2.898-.777M13.95 4.05l-2.122 2.122m-5.657 5.656l-2.12 2.122"/></svg>`
}

const PenIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536m-2.036-5.036a2.5 2.5 0 113.536 3.536L6.5 21.036H3v-3.572L16.732 3.732z"/></svg>`
}

const LineIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 19l14-14"/></svg>`
}

const ArrowIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3"/></svg>`
}

const RectangleIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 5a1 1 0 011-1h14a1 1 0 011 1v14a1 1 0 01-1 1H5a1 1 0 01-1-1V5z"/></svg>`
}

const CircleIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" stroke-width="2"/></svg>`
}

const TextIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>`
}

const StickyIcon = {
  template: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z"/></svg>`
}
</script>

<style scoped>
.canvas-annotation-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
}

.canvas-wrapper {
  flex: 1;
  overflow: hidden;
}

#annotation-canvas {
  display: block;
}

.animate-spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}
</style>
