<template>
  <div class="flex flex-col h-screen bg-white text-gray-900">
    <!-- Loading State -->
    <div v-if="flaskStore.loading" class="flex-1 flex items-center justify-center bg-gray-50">
      <div class="text-center">
        <div class="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-600 mb-4"></div>
        <p class="text-gray-600">Loading Flask...</p>
      </div>
    </div>

    <!-- Error State -->
    <div v-else-if="!flask" class="flex-1 flex items-center justify-center bg-gray-50">
      <div class="text-center">
        <svg class="w-16 h-16 mx-auto text-red-500 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
        </svg>
        <h2 class="text-xl font-semibold text-gray-900 mb-2">Flask Not Found</h2>
        <p class="text-gray-600 mb-4">This Flask doesn't exist or you don't have access to it.</p>
        <router-link to="/" class="text-blue-600 hover:text-blue-700">← Back to Dashboard</router-link>
      </div>
    </div>

    <!-- Main Content -->
    <template v-else>
      <!-- Clean Modern Header (White Background like Flask.do) -->
      <div class="flex items-center justify-between px-8 py-4 bg-white border-b border-gray-200">
        <div class="flex items-center gap-6">
          <router-link to="/" class="text-gray-600 hover:text-gray-900 transition" title="Back to Dashboard">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"/>
            </svg>
          </router-link>
          <div>
            <h1 class="text-2xl font-bold text-gray-900">{{ flask.title }}</h1>
            <p class="text-sm text-gray-500 mt-1">{{ formatCount(flask.comments_count) }} comments</p>
          </div>
        </div>
        <div class="flex items-center gap-3">
          <!-- Undo/Redo Buttons -->
          <div class="flex items-center gap-1 border-r border-gray-300 pr-3">
            <button
              @click="handleUndo"
              :disabled="!canUndo"
              class="p-2 rounded-lg transition-colors disabled:opacity-40 disabled:cursor-not-allowed"
              :class="canUndo ? 'hover:bg-gray-100 text-gray-700' : 'text-gray-400'"
              title="Undo (Ctrl+Z)"
              aria-label="Undo last action"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
              </svg>
            </button>
            <button
              @click="handleRedo"
              :disabled="!canRedo"
              class="p-2 rounded-lg transition-colors disabled:opacity-40 disabled:cursor-not-allowed"
              :class="canRedo ? 'hover:bg-gray-100 text-gray-700' : 'text-gray-400'"
              title="Redo (Ctrl+Y)"
              aria-label="Redo last action"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 10h-10a8 8 0 00-8 8v2M21 10l-6 6m6-6l-6-6"/>
              </svg>
            </button>
          </div>

          <!-- Activity Feed -->
          <div class="border-r border-gray-300 pr-3">
            <ActivityFeed
              :activities="activities"
              @mark-read="markActivityAsRead"
              @mark-all-read="markAllActivitiesAsRead"
              @clear-all="clearAllActivities"
              @activity-click="handleActivityClick"
            />
          </div>

          <!-- Bulk Select Toggle -->
          <button
            @click="toggleBulkSelectMode"
            class="p-2 rounded-lg transition-colors border-r border-gray-300 pr-3"
            :class="bulkSelectMode ? 'bg-blue-100 text-blue-700' : 'text-gray-700 hover:bg-gray-100'"
            :title="bulkSelectMode ? 'Exit bulk select mode' : 'Bulk select comments'"
            :aria-label="bulkSelectMode ? 'Exit bulk select mode' : 'Enter bulk select mode'"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"/>
            </svg>
          </button>

          <!-- Filter Button -->
          <button
            @click="showFilterSidebar = !showFilterSidebar"
            class="px-6 py-2.5 bg-gray-600 text-white rounded-xl hover:bg-gray-700 transition font-medium text-sm shadow-sm flex items-center gap-2"
            title="Filter comments"
            :class="{ 'bg-gray-700': showFilterSidebar || filterState.tagIds.length > 0 }"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 4a1 1 0 011-1h16a1 1 0 011 1v2.586a1 1 0 01-.293.707l-6.414 6.414a1 1 0 00-.293.707V17l-4 4v-6.586a1 1 0 00-.293-.707L3.293 7.293A1 1 0 013 6.586V4z"/>
            </svg>
            Filter
            <span v-if="filterState.tagIds.length > 0" class="px-2 py-0.5 bg-white text-gray-900 rounded-full text-xs font-bold">
              {{ filterState.tagIds.length }}
            </span>
          </button>

          <!-- Tags Button -->
          <button
            @click="showTagModal = true"
            class="px-6 py-2.5 bg-purple-600 text-white rounded-xl hover:bg-purple-700 transition font-medium text-sm shadow-sm flex items-center gap-2"
            title="Manage tags"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
            </svg>
            Tags
          </button>

          <!-- Share Button -->
          <button
            @click="showShareModal = true"
            class="px-6 py-2.5 bg-blue-600 text-white rounded-xl hover:bg-blue-700 transition font-medium text-sm shadow-sm"
            title="Share this Flask with others"
          >
            Share
          </button>

          <!-- Settings Button -->
          <button
            @click="showSettingsPanel = true"
            class="p-2 rounded-lg transition-colors text-gray-700 hover:bg-gray-100"
            title="Settings"
            aria-label="Open settings"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/>
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
            </svg>
          </button>

          <!-- User Dropdown -->
          <UserDropdown />
        </div>
      </div>

      <!-- Main Content Area (Pure Black Background like Flask.do) -->
      <div class="flex-1 flex flex-col bg-black">
        <!-- Video Player Section - Fixed height -->
        <div class="flex-shrink-0 w-full bg-black relative" style="height: 35vh; min-height: 280px; max-height: 380px;">
          <!-- Skip Buttons Overlay -->
          <div class="absolute inset-0 z-10 pointer-events-none flex items-center justify-between px-8">
            <!-- Skip Back 10s -->
            <button
              @click="skipSeconds(-10)"
              class="pointer-events-auto p-3 bg-black/60 hover:bg-black/80 backdrop-blur-sm rounded-full text-white transition-all duration-200 hover:scale-110 shadow-lg"
              title="Skip back 10 seconds (J)"
              aria-label="Skip back 10 seconds"
            >
              <div class="flex items-center gap-1">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
                </svg>
                <span class="text-xs font-bold">-10s</span>
              </div>
            </button>

            <!-- Skip Forward 10s -->
            <button
              @click="skipSeconds(10)"
              class="pointer-events-auto p-3 bg-black/60 hover:bg-black/80 backdrop-blur-sm rounded-full text-white transition-all duration-200 hover:scale-110 shadow-lg"
              title="Skip forward 10 seconds (L)"
              aria-label="Skip forward 10 seconds"
            >
              <div class="flex items-center gap-1">
                <span class="text-xs font-bold">+10s</span>
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
                </svg>
              </div>
            </button>
          </div>

          <div class="w-full h-full px-4 py-3 flex items-center justify-center" v-if="flask">
            <div class="w-full h-full max-w-6xl">
              <VideoPlayer
                v-if="flask.video_url"
                ref="videoPlayerRef"
                :video-url="getVideoUrl(flask)"
                :source-type="flask.video_source_type || 'youtube'"
                :comments="flaskStore.comments"
                @timeUpdate="handleTimeUpdate"
                @durationChange="handleVideoDuration"
                class="w-full h-full"
              />
              <!-- Loading State for Video -->
              <div v-else class="w-full h-full flex items-center justify-center bg-gray-900 rounded-lg">
                <div class="text-center">
                  <div class="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500 mb-4"></div>
                  <p class="text-gray-400">Loading video...</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Timeline Ruler (Directly Under Video) -->
        <div class="flex-shrink-0">
          <TimelineRuler
            v-if="flask && flask.video_url"
            :comments="flaskStore.comments || []"
            :current-time="currentTime"
            :video-duration="videoDuration || 600"
            @seek="handleTimelineSeek"
          />
        </div>

        <!-- Canvas Section (Comments Area) - Takes remaining space -->
        <div class="flex-1 relative bg-black" style="min-height: 0; padding-bottom: 120px;">
          <!-- Bulk Actions Toolbar -->
          <Transition name="slide-up">
            <div
              v-if="bulkSelectMode && selectedCommentIds.length > 0"
              class="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-50 bg-gray-900/95 backdrop-blur-md rounded-xl shadow-2xl border border-gray-700 px-6 py-4"
            >
              <div class="flex items-center gap-4">
                <!-- Selection Count -->
                <div class="flex items-center gap-2 text-white border-r border-gray-700 pr-4">
                  <svg class="w-5 h-5 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                  </svg>
                  <span class="font-semibold">{{ selectedCommentIds.length }} selected</span>
                </div>

                <!-- Select All / Deselect All -->
                <button
                  @click="toggleSelectAll"
                  class="px-4 py-2 bg-gray-800 hover:bg-gray-700 text-white rounded-lg text-sm font-medium transition-colors"
                >
                  {{ selectedCommentIds.length === filteredComments.length ? 'Deselect All' : 'Select All' }}
                </button>

                <!-- Assign Tag -->
                <button
                  @click="showBulkTagSelector = true"
                  class="px-4 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-lg text-sm font-medium transition-colors flex items-center gap-2"
                >
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
                  </svg>
                  Assign Tag
                </button>

                <!-- Delete Selected -->
                <button
                  @click="handleBulkDelete"
                  class="px-4 py-2 bg-red-600 hover:bg-red-700 text-white rounded-lg text-sm font-medium transition-colors flex items-center gap-2"
                >
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                  </svg>
                  Delete ({{ selectedCommentIds.length }})
                </button>

                <!-- Cancel -->
                <button
                  @click="cancelBulkSelect"
                  class="px-4 py-2 bg-gray-800 hover:bg-gray-700 text-gray-300 rounded-lg text-sm font-medium transition-colors"
                >
                  Cancel
                </button>
              </div>
            </div>
          </Transition>

          <DraggableCanvasTimeline
            v-if="flask && flask.video_url"
            :comments="filteredComments"
            :current-time="currentTime"
            :video-duration="videoDuration || 600"
            :available-tags="flaskStore.tags || []"
            :bulk-select-mode="bulkSelectMode"
            :selected-comment-ids="selectedCommentIds"
            @seek="handleTimelineSeek"
            @comment-click="handleCommentClick"
            @add-comment="handleAddComment"
            @edit-comment="handleEditComment"
            @delete-comment="handleDeleteComment"
            @update-position="handleUpdatePosition"
            @reply-comment="handleReplyComment"
            @assign-tag="handleAssignTag"
            @toggle-select="toggleCommentSelection"
          />
        </div>

        <!-- Comment Input Box (EXACT Flask specs: 48px height, 24px radius pill) - FIXED AT BOTTOM -->
        <div class="fixed bottom-0 left-0 right-0 backdrop-blur-md shadow-2xl" style="background: rgba(0, 0, 0, 0.95); border-top: 1px solid rgba(255, 255, 255, 0.08); z-index: 1100;">
          <div class="max-w-4xl mx-auto px-4 py-3">
            <div class="flex items-center gap-3">
              <!-- Record Button (Flask design: red circle icon) -->
              <button
                @click="showVideoRecorder = true"
                class="flex items-center gap-2 px-4 transition-all duration-normal hover:scale-105"
                style="height: 48px; color: rgba(255, 255, 255, 0.7);"
                title="Record a video comment"
              >
                <div class="w-3 h-3 bg-red-500 rounded-full"></div>
                <span class="text-sm font-medium">Record</span>
              </button>

              <!-- Comment Input (EXACT Flask specs: 48px height, 24px pill radius) -->
              <input
                ref="commentInput"
                v-model="newCommentText"
                type="text"
                placeholder="Leave your comment..."
                class="flex-1 px-6 text-white transition-all duration-normal focus:outline-none font-sans"
                style="
                  height: 48px;
                  border-radius: 24px;
                  background: rgba(255, 255, 255, 0.05);
                  border: 1px solid rgba(255, 255, 255, 0.1);
                  font-size: 14px;
                "
                :style="{
                  'border-color': newCommentText ? 'rgba(96, 165, 250, 0.5)' : 'rgba(255, 255, 255, 0.1)'
                }"
                @keyup.enter="quickAddComment"
              />

              <!-- Send Button (Arrow icon) -->
              <button
                @click="quickAddComment"
                :disabled="!newCommentText.trim()"
                class="flex items-center justify-center transition-all duration-fast disabled:opacity-40 disabled:cursor-not-allowed hover:scale-105"
                style="
                  width: 48px;
                  height: 48px;
                  border-radius: 24px;
                  background: #60A5FA;
                  color: white;
                "
                :style="{
                  background: newCommentText.trim() ? '#60A5FA' : 'rgba(255, 255, 255, 0.1)'
                }"
                title="Send comment"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/>
                </svg>
              </button>
            </div>

            <!-- Reply Indicator -->
            <div v-if="replyingToCommentId" class="mt-2 flex items-center justify-between px-3 py-2 rounded-lg" style="background: rgba(167, 139, 250, 0.1); border: 1px solid rgba(167, 139, 250, 0.3);">
              <div class="flex items-center gap-2 text-sm" style="color: #A78BFA;">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6"/>
                </svg>
                <span class="font-medium">Replying to comment #{{ replyingToCommentId }}</span>
              </div>
              <button
                @click="replyingToCommentId = null"
                class="text-gray-400 hover:text-white transition-colors"
                title="Cancel reply"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
                </svg>
              </button>
            </div>

            <!-- Current Time Display - More Prominent -->
            <div class="mt-2 flex items-center gap-2 text-sm font-medium" style="color: rgba(255, 255, 255, 0.7);">
              <svg class="w-5 h-5" style="color: #60A5FA;" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
              </svg>
              <span>
                Comment at <span class="text-lg font-bold font-mono px-2 py-1 rounded" style="color: #60A5FA; background: rgba(96, 165, 250, 0.1);">{{ formatTime(currentTime) }}</span>
              </span>
            </div>
          </div>
        </div>
      </div>

        <!-- OLD TIMELINE - KEEPING FOR REFERENCE, REMOVE LATER -->
        <div v-if="false" class="h-80 border-t border-gray-800 bg-gradient-to-b from-gray-900 to-black overflow-y-auto">
          <div class="max-w-6xl mx-auto p-4">
            <!-- Timeline with markers -->
            <div class="mb-6">
              <div class="flex items-center justify-between mb-2">
                <div class="flex items-center gap-2 text-sm text-gray-400">
                  <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                    <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
                  </svg>
                  <span>{{ formatTime(currentTime) }} / {{ formatTime(videoDuration) }}</span>
                </div>
                <div class="flex items-center gap-2">
                  <!-- Filter Tags -->
                  <TagFilter v-if="flaskStore.tags.length > 0" @filter-change="handleFilterChange" />
                </div>
              </div>

              <!-- Enhanced Timeline -->
              <div class="relative h-24 bg-gray-800 rounded-lg overflow-hidden border border-gray-700">
                <!-- Progress bar (watched portion) -->
                <div
                  class="absolute top-0 left-0 h-full bg-gradient-to-r from-blue-500/20 to-blue-600/20"
                  :style="{ width: `${(currentTime / videoDuration) * 100}%` }"
                ></div>

                <!-- Timeline track -->
                <div
                  ref="timelineTrack"
                  @click="seekToClick"
                  @mouseenter="showTimelineHover = true"
                  @mouseleave="showTimelineHover = false"
                  @mousemove="handleTimelineHover"
                  class="absolute inset-0 cursor-pointer group"
                >
                  <!-- Comment range markers (with width for ranges) -->
                  <div
                    v-for="comment in flaskStore.comments"
                    :key="comment.id"
                    class="absolute top-0 bottom-0 transition-all"
                    :style="{
                      left: `${(comment.timestamp / videoDuration) * 100}%`,
                      width: comment.end_timestamp ? `${((comment.end_timestamp - comment.timestamp) / videoDuration) * 100}%` : '2px'
                    }"
                  >
                    <!-- Range background for time-range comments -->
                    <div
                      v-if="comment.end_timestamp"
                      class="w-full h-full opacity-30"
                      :style="{ backgroundColor: getCommentColor(comment) }"
                    ></div>

                    <!-- Marker line -->
                    <div class="absolute left-0 w-0.5 h-full bg-white opacity-70"></div>

                    <!-- Marker dot with hover effect -->
                    <div
                      class="absolute top-1/2 left-0 transform -translate-x-1/2 -translate-y-1/2 w-3 h-3 rounded-full border-2 border-white transition-all group-hover:w-4 group-hover:h-4 shadow-lg"
                      :style="{ backgroundColor: getCommentColor(comment) }"
                      :title="comment.text"
                    ></div>
                  </div>

                  <!-- Current time indicator (playhead) -->
                  <div
                    class="absolute top-0 bottom-0 w-0.5 bg-red-500 z-10"
                    :style="{ left: `${(currentTime / videoDuration) * 100}%` }"
                  >
                    <!-- Playhead handle -->
                    <div class="absolute -top-1 left-1/2 transform -translate-x-1/2 w-3 h-3 bg-red-500 rounded-full border-2 border-white shadow-lg"></div>
                    <!-- Playhead arrow -->
                    <div class="absolute -top-2 left-1/2 transform -translate-x-1/2 w-0 h-0 border-l-4 border-r-4 border-t-4 border-transparent border-t-red-500"></div>
                  </div>

                  <!-- Hover preview -->
                  <div
                    v-if="showTimelineHover && hoverTime !== null"
                    class="absolute top-0 bottom-0 w-0.5 bg-white opacity-50 pointer-events-none"
                    :style="{ left: `${(hoverTime / videoDuration) * 100}%` }"
                  >
                    <div class="absolute -top-8 left-1/2 transform -translate-x-1/2 bg-black text-white text-xs px-2 py-1 rounded whitespace-nowrap">
                      {{ formatTime(hoverTime) }}
                    </div>
                  </div>
                </div>

                <!-- Time labels with better contrast -->
                <div class="absolute bottom-2 left-3 right-3 flex justify-between text-xs font-medium text-gray-400 pointer-events-none">
                  <span>0:00</span>
                  <span v-if="videoDuration > 60">{{ formatTime(videoDuration / 2) }}</span>
                  <span>{{ formatTime(videoDuration) }}</span>
                </div>
              </div>
            </div>

            <!-- Comments Grid -->
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              <div
                v-for="comment in filteredComments"
                :key="comment.id"
                class="bg-gray-800 rounded-xl p-4 hover:bg-gray-750 transition cursor-pointer border border-gray-700"
                :class="{ 'opacity-50': comment.is_resolved, 'ring-2 ring-blue-500': Math.abs(comment.timestamp - currentTime) < 1 }"
                @click="seekToComment(comment.timestamp)"
              >
                <!-- Comment Header -->
                <div class="flex items-start justify-between mb-2">
                  <div class="flex items-center gap-2">
                    <div class="w-8 h-8 rounded-full bg-gradient-to-br from-blue-500 to-purple-500 flex items-center justify-center text-xs font-bold">
                      {{ comment.author.display_name?.charAt(0).toUpperCase() }}
                    </div>
                    <div>
                      <p class="text-sm font-medium text-white">{{ comment.author.display_name }}</p>
                      <p class="text-xs text-gray-500">{{ formatTimestamp(comment.timestamp) }}</p>
                    </div>
                  </div>
                  <span v-if="comment.is_resolved" class="px-2 py-0.5 bg-green-600 text-white text-xs rounded-full">
                    ✓
                  </span>
                </div>

                <!-- Comment Content -->
                <p class="text-sm text-gray-300 mb-2 line-clamp-3">{{ comment.text }}</p>

                <!-- Video Comment Preview -->
                <div v-if="comment.comment_type === 'video' && comment.recording_url" class="mb-2">
                  <div class="relative bg-black rounded overflow-hidden group">
                    <video :src="`http://localhost:5001${comment.recording_url}`" class="w-full h-24 object-cover"></video>
                    <div class="absolute inset-0 bg-black bg-opacity-0 group-hover:bg-opacity-30 transition flex items-center justify-center">
                      <svg class="w-8 h-8 text-white opacity-0 group-hover:opacity-100 transition" fill="currentColor" viewBox="0 0 20 20">
                        <path d="M6.3 2.841A1.5 1.5 0 004 4.11V15.89a1.5 1.5 0 002.3 1.269l9.344-5.89a1.5 1.5 0 000-2.538L6.3 2.84z"/>
                      </svg>
                    </div>
                  </div>
                </div>

                <!-- Tags -->
                <div v-if="comment.tags && comment.tags.length > 0" class="flex flex-wrap gap-1 mb-2">
                  <span
                    v-for="tag in comment.tags"
                    :key="tag.id"
                    class="px-2 py-0.5 rounded-full text-xs font-medium text-white"
                    :style="{ backgroundColor: tag.color }"
                  >
                    {{ tag.name }}
                  </span>
                </div>

                <!-- Reactions -->
                <div v-if="comment.reactions && comment.reactions.length > 0" class="flex items-center gap-1 mb-2">
                  <button
                    v-for="reaction in comment.reactions"
                    :key="reaction.emoji"
                    class="px-2 py-0.5 bg-gray-700 hover:bg-gray-600 rounded-full text-xs transition"
                  >
                    {{ reaction.emoji }} {{ reaction.count }}
                  </button>
                </div>

                <!-- Comment Actions -->
                <div class="flex items-center gap-2 text-xs pt-2 border-t border-gray-700">
                  <button class="text-gray-400 hover:text-white transition">Reply</button>
                  <button v-if="!comment.is_resolved" class="text-gray-400 hover:text-green-400 transition">Resolve</button>
                  <span v-if="comment.replies && comment.replies.length > 0" class="text-gray-500">
                    {{ comment.replies.length }} {{ comment.replies.length === 1 ? 'reply' : 'replies' }}
                  </span>
                </div>
              </div>

              <!-- Add Comment Card -->
              <button
                @click="showTextCommentForm = true"
                class="bg-gray-800 rounded-xl p-4 border-2 border-dashed border-gray-600 hover:border-blue-500 transition flex flex-col items-center justify-center min-h-[200px] text-gray-400 hover:text-white"
              >
                <svg class="w-8 h-8 mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
                </svg>
                <p class="text-sm font-medium">Add Comment</p>
                <p class="text-xs mt-1">at {{ formatTime(currentTime) }}</p>
              </button>
            </div>
          </div>
        </div>

      <!-- Floating Action Button -->
      <div class="fixed bottom-6 right-6 flex flex-col gap-3 z-50">
        <!-- Video Comment -->
        <button
          @click="showVideoRecorder = true"
          class="w-14 h-14 bg-red-600 hover:bg-red-700 rounded-full shadow-lg flex items-center justify-center transition hover:scale-110"
          title="Record a video comment at current timestamp"
        >
          <svg class="w-6 h-6 text-white" fill="currentColor" viewBox="0 0 20 20">
            <path d="M2 6a2 2 0 012-2h6a2 2 0 012 2v8a2 2 0 01-2 2H4a2 2 0 01-2-2V6zM14.553 7.106A1 1 0 0014 8v4a1 1 0 00.553.894l2 1A1 1 0 0018 13V7a1 1 0 00-1.447-.894l-2 1z"/>
          </svg>
        </button>
      </div>

      <!-- Text Comment Modal -->
      <div v-if="showTextCommentForm" class="fixed inset-0 bg-black bg-opacity-75 flex items-center justify-center z-50 p-4" @click.self="showTextCommentForm = false">
        <div class="bg-gray-900 rounded-2xl p-6 max-w-md w-full border border-gray-700">
          <h3 class="text-xl font-bold text-white mb-4">Add Comment</h3>

          <div class="mb-4">
            <div class="flex items-center gap-2 mb-2 text-sm text-gray-400">
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/>
              </svg>
              <span class="font-semibold text-white">{{ formatTimestamp(commentTimestamp) }}</span>
            </div>
          </div>

          <textarea
            v-model="newCommentText"
            placeholder="What's your feedback?"
            rows="4"
            class="w-full px-4 py-3 bg-gray-800 text-white rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none resize-none"
          />

          <div class="flex gap-3 mt-4">
            <button
              @click="showTextCommentForm = false"
              class="flex-1 px-4 py-2 bg-gray-700 hover:bg-gray-600 text-white rounded-lg transition"
            >
              Cancel
            </button>
            <button
              @click="submitComment"
              :disabled="!newCommentText.trim()"
              class="flex-1 px-4 py-2 bg-blue-600 hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed text-white rounded-lg transition font-medium"
            >
              Post Comment
            </button>
          </div>
        </div>
      </div>

      <!-- Video Recorder Modal -->
      <VideoRecorder
        v-if="showVideoRecorder"
        :flask-id="flask.id"
        :timestamp="currentTime"
        @close="showVideoRecorder = false"
        @recorded="handleRecordingComplete"
      />

      <!-- Share Modal -->
      <ShareModal
        v-if="showShareModal"
        :share-url="shareUrl"
        :current-permission="flask.permission || 'edit'"
        @close="showShareModal = false"
        @save="handlePermissionSave"
      />

      <!-- Tag Management Modal -->
      <TagManagementModal
        :show="showTagModal"
        :flask-id="flask.id"
        @close="showTagModal = false"
        @tag-created="handleTagCreated"
      />

      <!-- Bulk Tag Selector Modal -->
      <Transition name="modal">
        <div
          v-if="showBulkTagSelector"
          class="fixed inset-0 bg-black/70 backdrop-blur-sm flex items-center justify-center z-[9999]"
          @click="showBulkTagSelector = false"
        >
          <div
            class="bg-gray-900 rounded-xl shadow-2xl border border-gray-700 p-6 max-w-md w-full mx-4"
            @click.stop
          >
            <div class="flex items-center justify-between mb-4">
              <h3 class="text-xl font-bold text-white">Assign Tag to {{ selectedCommentIds.length }} Comments</h3>
              <button
                @click="showBulkTagSelector = false"
                class="text-gray-400 hover:text-white transition-colors"
                aria-label="Close tag selector"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
                </svg>
              </button>
            </div>

            <div v-if="flaskStore.tags.length === 0" class="text-center py-8 text-gray-500">
              <p class="text-sm">No tags available</p>
              <button
                @click="showTagModal = true; showBulkTagSelector = false"
                class="mt-3 text-sm text-blue-500 hover:text-blue-400 transition-colors"
              >
                Create your first tag
              </button>
            </div>

            <div v-else class="space-y-2 max-h-96 overflow-y-auto">
              <button
                v-for="tag in flaskStore.tags"
                :key="tag.id"
                @click="handleBulkTagAssign(tag.id)"
                class="w-full p-3 rounded-lg border border-gray-700 hover:border-gray-600 bg-gray-800 hover:bg-gray-750 transition-all text-left"
              >
                <div class="flex items-center gap-3">
                  <div
                    class="px-3 py-1 rounded-full text-white font-medium text-sm flex-1"
                    :style="{
                      backgroundColor: tag.color,
                      boxShadow: `0 0 15px ${tag.color}33`
                    }"
                  >
                    {{ tag.name }}
                  </div>
                </div>
              </button>
            </div>

            <div class="mt-4 flex justify-end">
              <button
                @click="showBulkTagSelector = false"
                class="px-4 py-2 bg-gray-800 hover:bg-gray-700 text-white rounded-lg text-sm font-medium transition-colors"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      </Transition>

      <!-- Filter Sidebar -->
      <Transition name="slide-left">
        <div
          v-if="showFilterSidebar"
          class="fixed top-0 right-0 h-full w-80 bg-gray-900 border-l border-gray-800 shadow-2xl z-40 flex flex-col"
        >
          <!-- Sidebar Header -->
          <div class="flex items-center justify-between p-6 border-b border-gray-800">
            <h2 class="text-xl font-bold text-white flex items-center gap-2">
              <svg class="w-5 h-5 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 4a1 1 0 011-1h16a1 1 0 011 1v2.586a1 1 0 01-.293.707l-6.414 6.414a1 1 0 00-.293.707V17l-4 4v-6.586a1 1 0 00-.293-.707L3.293 7.293A1 1 0 013 6.586V4z"/>
              </svg>
              Filter Comments
            </h2>
            <button
              @click="showFilterSidebar = false"
              class="text-gray-400 hover:text-white transition-colors"
            >
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
              </svg>
            </button>
          </div>

          <!-- Sidebar Content -->
          <div class="flex-1 overflow-y-auto p-6">
            <!-- Active Filters Count -->
            <div v-if="filterState.tagIds.length > 0 || filterState.showUntagged" class="mb-6 p-4 bg-blue-900/20 border border-blue-700/30 rounded-lg">
              <div class="flex items-center justify-between">
                <div class="flex items-center gap-2">
                  <svg class="w-5 h-5 text-blue-500" fill="currentColor" viewBox="0 0 20 20">
                    <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/>
                  </svg>
                  <span class="text-blue-400 font-medium">
                    {{ filterState.tagIds.length + (filterState.showUntagged ? 1 : 0) }} filter{{ (filterState.tagIds.length + (filterState.showUntagged ? 1 : 0)) === 1 ? '' : 's' }} active
                  </span>
                </div>
                <button
                  @click="clearFilters"
                  class="text-sm text-gray-400 hover:text-white transition-colors"
                >
                  Clear
                </button>
              </div>
            </div>

            <!-- Filter Mode (All vs Any) -->
            <div v-if="filterState.tagIds.length > 1" class="mb-6">
              <label class="block text-sm font-medium text-gray-400 mb-3">Match Mode</label>
              <div class="flex gap-2">
                <button
                  @click="filterState.mode = 'any'"
                  class="flex-1 px-4 py-2 rounded-lg font-medium text-sm transition-all"
                  :class="filterState.mode === 'any' ? 'bg-blue-600 text-white' : 'bg-gray-800 text-gray-400 hover:bg-gray-700'"
                >
                  Any Tag
                </button>
                <button
                  @click="filterState.mode = 'all'"
                  class="flex-1 px-4 py-2 rounded-lg font-medium text-sm transition-all"
                  :class="filterState.mode === 'all' ? 'bg-blue-600 text-white' : 'bg-gray-800 text-gray-400 hover:bg-gray-700'"
                >
                  All Tags
                </button>
              </div>
              <p class="text-xs text-gray-500 mt-2">
                {{ filterState.mode === 'any' ? 'Show comments with at least one selected tag' : 'Show comments with all selected tags' }}
              </p>
            </div>

            <!-- Show Untagged Option -->
            <div class="mb-6 p-4 bg-gray-800 rounded-lg border border-gray-700">
              <label class="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  v-model="filterState.showUntagged"
                  class="w-4 h-4 rounded border-gray-600 bg-gray-700 text-blue-600 focus:ring-2 focus:ring-blue-500 focus:ring-offset-0"
                />
                <div>
                  <div class="text-sm font-medium text-white">Show Untagged</div>
                  <div class="text-xs text-gray-400">Include comments without tags</div>
                </div>
              </label>
            </div>

            <!-- Tags List -->
            <div>
              <label class="block text-sm font-medium text-gray-400 mb-3">
                Filter by Tags ({{ flaskStore.tags.length }})
              </label>

              <!-- No Tags State -->
              <div v-if="flaskStore.tags.length === 0" class="text-center py-8 text-gray-500">
                <svg class="w-12 h-12 mx-auto mb-3 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
                </svg>
                <p class="text-sm">No tags yet</p>
                <button
                  @click="showTagModal = true; showFilterSidebar = false"
                  class="mt-3 text-sm text-blue-500 hover:text-blue-400 transition-colors"
                >
                  Create your first tag
                </button>
              </div>

              <!-- Tags Checkboxes -->
              <div v-else class="space-y-2">
                <label
                  v-for="tag in flaskStore.tags"
                  :key="tag.id"
                  class="flex items-center gap-3 p-3 bg-gray-800 rounded-lg border border-gray-700 hover:border-gray-600 cursor-pointer transition-all"
                  :class="{ 'border-gray-500 bg-gray-750': filterState.tagIds.includes(tag.id) }"
                >
                  <input
                    type="checkbox"
                    :value="tag.id"
                    v-model="filterState.tagIds"
                    class="w-4 h-4 rounded border-gray-600 bg-gray-700 text-blue-600 focus:ring-2 focus:ring-blue-500 focus:ring-offset-0"
                  />
                  <div
                    class="px-3 py-1 rounded-full text-white font-medium text-sm flex-1"
                    :style="{
                      backgroundColor: tag.color,
                      boxShadow: `0 0 15px ${tag.color}33`
                    }"
                  >
                    {{ tag.name }}
                  </div>
                  <span class="text-xs text-gray-500">
                    {{ getTagCommentCount(tag.id) }}
                  </span>
                </label>
              </div>
            </div>
          </div>

          <!-- Sidebar Footer -->
          <div class="p-6 border-t border-gray-800">
            <button
              @click="showFilterSidebar = false"
              class="w-full px-4 py-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium transition-colors"
            >
              Apply Filters
            </button>
          </div>
        </div>
      </Transition>

      <!-- Backdrop for Filter Sidebar -->
      <Transition name="fade">
        <div
          v-if="showFilterSidebar"
          class="fixed inset-0 bg-black/50 backdrop-blur-sm z-30"
          @click="showFilterSidebar = false"
        ></div>
      </Transition>

      <!-- Settings Panel -->
      <SettingsPanel
        :show="showSettingsPanel"
        :tags="flaskStore.tags || []"
        @close="showSettingsPanel = false"
      />

      <!-- Presence Indicator -->
      <PresenceIndicator
        v-if="flask"
        :active-users="flaskStore.activeUsers || []"
        :current-user="authStore.user"
        :typing-users="typingUserIds"
        :remote-cursors="remoteCursors"
      />

      <!-- Toast Notifications -->
      <ToastNotification
        v-for="toast in toasts"
        :key="toast.id"
        :type="toast.type"
        :title="toast.title"
        :message="toast.message"
        :duration="toast.duration"
        :position="toast.position"
        :persistent="toast.persistent"
        :closeable="toast.closeable"
        @close="removeToast(toast.id)"
      />

      <!-- Screen Reader Announcements (Live Region) -->
      <div class="sr-only" role="status" aria-live="polite" aria-atomic="true">
        {{ screenReaderAnnouncement }}
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useFlaskStore } from '../stores/flask'
import { useAuthStore } from '../stores/auth'
import { useToast } from '../composables/useToast'
import { useUndoRedo } from '../composables/useUndoRedo'
import VideoPlayer from '../components/VideoPlayer/VideoPlayer.vue'
import VideoRecorder from '../components/VideoPlayer/VideoRecorder.vue'
import TagFilter from '../components/Tags/TagFilter.vue'
import TagManagementModal from '../components/TagManagementModal.vue'
import TimelineRuler from '../components/Timeline/TimelineRuler.vue'
import DraggableCanvasTimeline from '../components/Timeline/DraggableCanvasTimeline.vue'
import ShareModal from '../components/Share/ShareModal.vue'
import PresenceIndicator from '../components/Presence/PresenceIndicator.vue'
import UserDropdown from '../components/UserDropdown.vue'
import ToastNotification from '../components/Toast/ToastNotification.vue'
import ActivityFeed from '../components/Activity/ActivityFeed.vue'
import SettingsPanel from '../components/Settings/SettingsPanel.vue'

const route = useRoute()
const flaskStore = useFlaskStore()
const authStore = useAuthStore()
const { toasts, removeToast, success, error, warning, info, loading } = useToast()
const { canUndo, canRedo, undo, redo, addAction } = useUndoRedo()

const videoPlayerRef = ref(null)
const screenReaderAnnouncement = ref('')
const timelineTrack = ref(null)
const commentInput = ref(null)
const currentTime = ref(0)
const videoDuration = ref(0)
const commentTimestamp = ref(0)

const showTextCommentForm = ref(false)
const showVideoRecorder = ref(false)
const showShareModal = ref(false)
const showTagModal = ref(false)
const showFilterSidebar = ref(false)
const showSettingsPanel = ref(false)

const newCommentText = ref('')
const replyingToCommentId = ref(null)
const filterState = ref({ tagIds: [], showUntagged: false, mode: 'any' })

// Presence state
const typingUserIds = ref([])
const remoteCursors = ref([])
// Example cursor format: [{ userId: 1, userName: 'John', x: 100, y: 200, color: '#3B82F6' }]

// Activity feed state
const activities = ref([])
// Activity format: [{ id, type, userName, userId, timestamp, read, preview?, tagName? }]
// Types: 'comment', 'reply', 'tag', 'view', 'edit', 'delete', 'join'

// Bulk actions state
const bulkSelectMode = ref(false)
const selectedCommentIds = ref([])
const showBulkTagSelector = ref(false)

const flask = computed(() => flaskStore.currentFlask)
const shareUrl = computed(() => {
  if (!flask.value) return ''
  return `${window.location.origin}/share/${flask.value.share_token}`
})

const filteredComments = computed(() => {
  // CHANGED: Include ALL comments (including threaded replies) to show connection lines
  let comments = [...flaskStore.comments]

  // Apply tag filters
  if (filterState.value.tagIds.length > 0 || filterState.value.showUntagged) {
    comments = comments.filter(comment => {
      const commentTagIds = comment.tags?.map(t => t.id) || []

      if (filterState.value.tagIds.length === 0) {
        return filterState.value.showUntagged && commentTagIds.length === 0
      }

      const matchesTags = filterState.value.mode === 'any'
        ? filterState.value.tagIds.some(id => commentTagIds.includes(id))
        : filterState.value.tagIds.every(id => commentTagIds.includes(id))

      const matchesUntagged = filterState.value.showUntagged && commentTagIds.length === 0

      return matchesTags || matchesUntagged
    })
  }

  return comments.sort((a, b) => a.timestamp - b.timestamp)
})

onMounted(async () => {
  const loadingToast = loading('Loading Flask...', '')

  try {
    const flaskId = parseInt(route.params.id)

    // Fetch Flask first
    await flaskStore.fetchFlask(flaskId)
    screenReaderAnnouncement.value = `Loaded ${flask.value?.title || 'Flask'}`

    // Then fetch comments and tags (can be parallel)
    const [commentsResult, tagsResult] = await Promise.allSettled([
      flaskStore.fetchComments(flaskId),
      flaskStore.fetchTags(flaskId)
    ])

    // Check for errors
    if (commentsResult.status === 'rejected') {
      warning('Failed to load some comments', 'Partial Load')
    }
    if (tagsResult.status === 'rejected') {
      warning('Failed to load tags', 'Partial Load')
    }

    // Connect socket after data is loaded
    try {
      flaskStore.connectSocket()
      flaskStore.joinFlask(flaskId)

      // Add "join" activity
      addActivity('join', {})
    } catch (socketError) {
      console.warn('Socket connection failed:', socketError)
      warning('Real-time updates unavailable', 'Connection Issue')
    }

    removeToast(loadingToast)
    success(`Loaded ${flask.value?.title || 'Flask'}`, '')
  } catch (err) {
    console.error('Failed to load Flask:', err)
    removeToast(loadingToast)
    error('Failed to load Flask. Please refresh the page.', 'Load Error')
    screenReaderAnnouncement.value = 'Failed to load Flask'
  }

  // Add keyboard shortcuts (Flask design specs)
  window.addEventListener('keydown', handleKeyboardShortcuts)
})

onUnmounted(() => {
  // Clean up keyboard shortcuts
  window.removeEventListener('keydown', handleKeyboardShortcuts)
})

function getVideoUrl(flask) {
  console.log('🔍 getVideoUrl called with flask:', {
    video_url: flask?.video_url,
    video_source_type: flask?.video_source_type,
    full_flask: flask
  })

  if (!flask || !flask.video_url) {
    console.log('❌ No flask or video_url found')
    return ''
  }

  // If it's a YouTube URL, return as-is
  if (flask.video_source_type === 'youtube') {
    console.log('▶️ YouTube video detected, returning:', flask.video_url)
    return flask.video_url
  }

  // For uploaded videos, prepend backend URL if needed
  if (flask.video_url.startsWith('/uploads/')) {
    const fullUrl = `http://localhost:5001${flask.video_url}`
    console.log('📹 Uploaded video detected, constructing URL:', fullUrl)
    return fullUrl
  }

  console.log('⚠️ Unknown video type, returning as-is:', flask.video_url)
  return flask.video_url
}

function handleTimeUpdate(time) {
  currentTime.value = time
}

function handleVideoDuration(duration) {
  videoDuration.value = duration
}

function handleFilterChange(filter) {
  filterState.value = filter
}

function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function formatTimestamp(seconds) {
  return `${formatTime(seconds)}`
}

function formatCount(count) {
  return count || 0
}

function getCommentColor(comment) {
  if (comment.tags && comment.tags.length > 0) {
    return comment.tags[0].color
  }
  return '#3B82F6'
}

function seekToComment(timestamp) {
  if (videoPlayerRef.value) {
    videoPlayerRef.value.seekTo(timestamp)
  }
}

function seekToClick(event) {
  const rect = timelineTrack.value.getBoundingClientRect()
  const x = event.clientX - rect.left
  const percentage = x / rect.width
  const time = percentage * videoDuration.value
  seekToComment(time)
}

async function submitComment() {
  if (!newCommentText.value.trim()) return

  try {
    await flaskStore.createComment(flask.value.id, {
      text: newCommentText.value,
      timestamp: currentTime.value,
      comment_type: 'text'
    })
    newCommentText.value = ''
    showTextCommentForm.value = false
    success('Comment posted', '')
    screenReaderAnnouncement.value = 'Comment posted successfully'
  } catch (err) {
    console.error('Failed to create comment:', err)
    error('Failed to create comment. Please try again.', 'Error')
    screenReaderAnnouncement.value = 'Failed to create comment'
  }
}

function handleRecordingComplete() {
  showVideoRecorder.value = false
  flaskStore.fetchComments(flask.value.id)
}

function handlePermissionSave(permission) {
  console.log('Permission updated:', permission)
  // Could make API call here to save permission
  // For now, just log the selected permission
}

function handleTagCreated(tag) {
  console.log('✅ Tag created:', tag)
  // Tags list will auto-refresh in the modal
}

async function handleAssignTag({ commentId, tagId }) {
  try {
    await flaskStore.assignTagToComment(commentId, tagId)

    // Find tag name for activity
    const tag = flaskStore.tags.find(t => t.id === tagId)

    // Add activity
    addActivity('tag', {
      tagName: tag?.name || 'Unknown Tag',
      commentId: commentId
    })

    // Refresh Flask to get updated comments with tags
    await flaskStore.fetchFlask(flask.value.id)
    success('Tag assigned', '')
    screenReaderAnnouncement.value = 'Tag assigned to comment'
  } catch (err) {
    console.error('Failed to assign tag:', err)
    error('Failed to assign tag. Please try again.', 'Error')
    screenReaderAnnouncement.value = 'Failed to assign tag'
  }
}

watch(() => currentTime.value, (newTime) => {
  commentTimestamp.value = newTime
})

// New handler methods for InfiniteCanvasTimeline
function handleTimelineSeek(timestamp) {
  if (videoPlayerRef.value) {
    videoPlayerRef.value.seekTo(timestamp)
  }

  // Auto-focus comment input for better UX
  setTimeout(() => {
    commentInput.value?.focus()
  }, 300) // Small delay to let video seek complete
}

function handleCommentClick(comment) {
  // Seek to comment timestamp
  if (videoPlayerRef.value) {
    videoPlayerRef.value.seekTo(comment.timestamp)
  }
}

async function handleAddComment(data) {
  try {
    await flaskStore.createComment(flask.value.id, {
      text: data.text,
      timestamp: data.timestamp,
      comment_type: 'text'
    })
    success('Comment added', '')
    screenReaderAnnouncement.value = 'Comment added successfully'
  } catch (err) {
    console.error('Failed to create comment:', err)
    error('Failed to create comment. Please try again.', 'Error')
    screenReaderAnnouncement.value = 'Failed to create comment'
  }
}

async function handleEditComment(data) {
  try {
    await flaskStore.updateComment(data.id, {
      text: data.text
    })

    // Add activity
    addActivity('edit', {
      preview: data.text,
      commentId: data.id
    })

    // Refresh comments to show updated text
    await flaskStore.fetchFlask(flask.value.id)
    success('Comment updated', '')
    screenReaderAnnouncement.value = 'Comment updated successfully'
  } catch (err) {
    console.error('Failed to edit comment:', err)
    error('Failed to edit comment. Please try again.', 'Error')
    screenReaderAnnouncement.value = 'Failed to edit comment'
  }
}

async function handleDeleteComment(commentId) {
  try {
    // Add activity before deleting
    addActivity('delete', {
      commentId: commentId
    })

    await flaskStore.deleteComment(commentId)

    // Refresh comments to remove deleted comment
    await flaskStore.fetchFlask(flask.value.id)
    success('Comment deleted', '')
    screenReaderAnnouncement.value = 'Comment deleted successfully'
  } catch (err) {
    console.error('Failed to delete comment:', err)
    error('Failed to delete comment. Please try again.', 'Error')
    screenReaderAnnouncement.value = 'Failed to delete comment'
  }
}

function handleReplyComment(parentComment) {
  console.log('Setting up reply to comment:', {
    id: parentComment.id,
    text: parentComment.text?.substring(0, 30)
  })

  // Set the parent comment ID for the next comment creation
  replyingToCommentId.value = parentComment.id

  // Focus the comment input and scroll to it
  setTimeout(() => {
    commentInput.value?.focus()
    commentInput.value?.scrollIntoView({ behavior: 'smooth', block: 'center' })
  }, 100)
}

async function handleUpdatePosition({ commentId, x, y }) {
  try {
    await flaskStore.updateCommentPosition(commentId, x, y)
    console.log(`✅ Comment #${commentId} moved to (${x}, ${y})`)
  } catch (error) {
    console.error('❌ Failed to update comment position:', error)
  }
}

async function quickAddComment() {
  if (!newCommentText.value.trim()) return

  try {
    const commentData = {
      text: newCommentText.value.trim(),
      timestamp: currentTime.value,
      comment_type: 'text'
    }

    // Include parent_id if replying to a comment
    if (replyingToCommentId.value) {
      commentData.parent_id = replyingToCommentId.value
      console.log('Creating reply comment:', {
        parentId: replyingToCommentId.value,
        text: commentData.text
      })
    }

    const result = await flaskStore.createComment(flask.value.id, commentData)

    // Add activity
    addActivity(commentData.parent_id ? 'reply' : 'comment', {
      preview: commentData.text,
      commentId: result?.id
    })

    newCommentText.value = ''
    replyingToCommentId.value = null // Clear reply state
    success(commentData.parent_id ? 'Reply posted' : 'Comment posted', '')
    screenReaderAnnouncement.value = commentData.parent_id ? 'Reply posted successfully' : 'Comment posted successfully'
  } catch (err) {
    console.error('Failed to create comment:', err)
    error('Failed to create comment. Please try again.', 'Error')
    screenReaderAnnouncement.value = 'Failed to create comment'
  }
}

function clearFilters() {
  filterState.value = {
    tagIds: [],
    showUntagged: false,
    mode: 'any'
  }
}

function getTagCommentCount(tagId) {
  return flaskStore.comments.filter(comment =>
    comment.tags?.some(tag => tag.id === tagId)
  ).length
}

// Skip seconds function
function skipSeconds(seconds) {
  if (videoPlayerRef.value) {
    const newTime = Math.max(0, Math.min(videoDuration.value, currentTime.value + seconds))
    videoPlayerRef.value.seekTo(newTime)
    screenReaderAnnouncement.value = `Skipped ${seconds > 0 ? 'forward' : 'back'} ${Math.abs(seconds)} seconds`
  }
}

// Undo/Redo handlers
async function handleUndo() {
  const result = await undo()
  if (result && result.success) {
    success('Undo successful', '')
    screenReaderAnnouncement.value = 'Action undone'
    // Refresh data
    await flaskStore.fetchFlask(flask.value.id)
  } else if (result) {
    error('Failed to undo', 'Error')
  }
}

async function handleRedo() {
  const result = await redo()
  if (result && result.success) {
    success('Redo successful', '')
    screenReaderAnnouncement.value = 'Action redone'
    // Refresh data
    await flaskStore.fetchFlask(flask.value.id)
  } else if (result) {
    error('Failed to redo', 'Error')
  }
}

// Bulk actions functions
function toggleBulkSelectMode() {
  bulkSelectMode.value = !bulkSelectMode.value
  if (!bulkSelectMode.value) {
    selectedCommentIds.value = []
    showBulkTagSelector.value = false
  }
  screenReaderAnnouncement.value = bulkSelectMode.value ? 'Bulk select mode enabled' : 'Bulk select mode disabled'
}

function toggleCommentSelection(commentId) {
  const index = selectedCommentIds.value.indexOf(commentId)
  if (index > -1) {
    selectedCommentIds.value.splice(index, 1)
  } else {
    selectedCommentIds.value.push(commentId)
  }
}

function toggleSelectAll() {
  if (selectedCommentIds.value.length === filteredComments.value.length) {
    selectedCommentIds.value = []
  } else {
    selectedCommentIds.value = filteredComments.value.map(c => c.id)
  }
}

function cancelBulkSelect() {
  selectedCommentIds.value = []
  bulkSelectMode.value = false
  showBulkTagSelector.value = false
}

async function handleBulkDelete() {
  if (selectedCommentIds.value.length === 0) return

  const confirmed = confirm(`Are you sure you want to delete ${selectedCommentIds.value.length} comment(s)?`)
  if (!confirmed) return

  try {
    const deletePromises = selectedCommentIds.value.map(id => flaskStore.deleteComment(id))
    await Promise.all(deletePromises)

    // Add activity for bulk delete
    addActivity('delete', {
      preview: `Deleted ${selectedCommentIds.value.length} comments`
    })

    success(`Deleted ${selectedCommentIds.value.length} comments`, '')
    screenReaderAnnouncement.value = `Deleted ${selectedCommentIds.value.length} comments successfully`

    selectedCommentIds.value = []
    await flaskStore.fetchFlask(flask.value.id)
  } catch (err) {
    console.error('Failed to delete comments:', err)
    error('Failed to delete some comments. Please try again.', 'Error')
  }
}

async function handleBulkTagAssign(tagId) {
  if (selectedCommentIds.value.length === 0) return

  try {
    const assignPromises = selectedCommentIds.value.map(commentId =>
      flaskStore.assignTagToComment(commentId, tagId)
    )
    await Promise.all(assignPromises)

    const tag = flaskStore.tags.find(t => t.id === tagId)

    // Add activity for bulk tag assign
    addActivity('tag', {
      tagName: tag?.name || 'Unknown Tag',
      preview: `Assigned tag to ${selectedCommentIds.value.length} comments`
    })

    success(`Tag assigned to ${selectedCommentIds.value.length} comments`, '')
    screenReaderAnnouncement.value = `Tag assigned to ${selectedCommentIds.value.length} comments successfully`

    selectedCommentIds.value = []
    showBulkTagSelector.value = false
    await flaskStore.fetchFlask(flask.value.id)
  } catch (err) {
    console.error('Failed to assign tag:', err)
    error('Failed to assign tag to some comments. Please try again.', 'Error')
  }
}

// Activity feed functions
let activityIdCounter = 0

function addActivity(type, data) {
  const activity = {
    id: ++activityIdCounter,
    type,
    userName: data.userName || authStore.user?.display_name || 'Unknown User',
    userId: data.userId || authStore.user?.id,
    timestamp: new Date().toISOString(),
    read: false,
    preview: data.preview,
    tagName: data.tagName,
    commentId: data.commentId
  }

  activities.value.push(activity)

  // Limit to 50 activities
  if (activities.value.length > 50) {
    activities.value.shift()
  }
}

function markActivityAsRead(activityId) {
  const activity = activities.value.find(a => a.id === activityId)
  if (activity) {
    activity.read = true
  }
}

function markAllActivitiesAsRead() {
  activities.value.forEach(a => a.read = true)
}

function clearAllActivities() {
  activities.value = []
}

function handleActivityClick(activity) {
  // Mark as read
  if (!activity.read) {
    markActivityAsRead(activity.id)
  }

  // Navigate based on activity type
  if (activity.commentId) {
    // Find the comment and seek to its timestamp
    const comment = flaskStore.comments.find(c => c.id === activity.commentId)
    if (comment && videoPlayerRef.value) {
      videoPlayerRef.value.seekTo(comment.timestamp)
      screenReaderAnnouncement.value = `Navigated to ${activity.type} at ${formatTime(comment.timestamp)}`
    }
  }
}

// EXACT Flask keyboard shortcuts from design specs
function handleKeyboardShortcuts(event) {
  // Don't trigger shortcuts when typing in inputs
  const isInputFocused = ['INPUT', 'TEXTAREA'].includes(event.target.tagName)

  // Ctrl+Z: Undo
  if ((event.ctrlKey || event.metaKey) && event.key === 'z' && !event.shiftKey) {
    event.preventDefault()
    handleUndo()
    return
  }

  // Ctrl+Y or Ctrl+Shift+Z: Redo
  if ((event.ctrlKey || event.metaKey) && (event.key === 'y' || (event.key === 'z' && event.shiftKey))) {
    event.preventDefault()
    handleRedo()
    return
  }

  // Space: Play/Pause (only if not in input)
  if (event.code === 'Space' && !isInputFocused) {
    event.preventDefault()
    if (videoPlayerRef.value) {
      const video = videoPlayerRef.value.$el?.querySelector('video')
      if (video) {
        video.paused ? video.play() : video.pause()
      }
    }
    return
  }

  // Don't process other shortcuts if in input field
  if (isInputFocused) return

  switch (event.key.toLowerCase()) {
    case 'arrowleft':
      // Left Arrow: -5s
      event.preventDefault()
      if (videoPlayerRef.value) {
        videoPlayerRef.value.seekTo(Math.max(0, currentTime.value - 5))
      }
      break

    case 'arrowright':
      // Right Arrow: +5s
      event.preventDefault()
      if (videoPlayerRef.value) {
        videoPlayerRef.value.seekTo(Math.min(videoDuration.value, currentTime.value + 5))
      }
      break

    case 'j':
      // J: Rewind 10s
      event.preventDefault()
      if (videoPlayerRef.value) {
        videoPlayerRef.value.seekTo(Math.max(0, currentTime.value - 10))
      }
      break

    case 'k':
      // K: Pause
      event.preventDefault()
      if (videoPlayerRef.value) {
        const video = videoPlayerRef.value.$el?.querySelector('video')
        if (video) video.pause()
      }
      break

    case 'l':
      // L: Forward 10s
      event.preventDefault()
      if (videoPlayerRef.value) {
        videoPlayerRef.value.seekTo(Math.min(videoDuration.value, currentTime.value + 10))
      }
      break

    case 'c':
      // C: Focus comment input
      event.preventDefault()
      document.querySelector('input[placeholder="Leave your comment..."]')?.focus()
      break

    case 'f':
      // F: Toggle fullscreen
      event.preventDefault()
      if (videoPlayerRef.value) {
        const videoContainer = videoPlayerRef.value.$el
        if (videoContainer) {
          if (!document.fullscreenElement) {
            videoContainer.requestFullscreen?.()
          } else {
            document.exitFullscreen?.()
          }
        }
      }
      break

    case '/':
      // /: Focus search/filter (if available)
      event.preventDefault()
      // Could be implemented when filter UI is added
      console.log('Filter shortcut (/) - to be implemented with filter UI')
      break
  }
}
</script>

<style scoped>
.line-clamp-3 {
  overflow: hidden;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
}

/* Slide-left transition for filter sidebar */
.slide-left-enter-active,
.slide-left-leave-active {
  transition: transform 0.3s cubic-bezier(0.33, 1, 0.68, 1);
}

.slide-left-enter-from {
  transform: translateX(100%);
}

.slide-left-leave-to {
  transform: translateX(100%);
}

/* Fade transition for backdrop */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
