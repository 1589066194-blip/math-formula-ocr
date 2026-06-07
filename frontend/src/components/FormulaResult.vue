<template>
  <div class="bg-white rounded-lg shadow p-6">
    <h2 class="text-lg font-semibold mb-4">📋 识别结果</h2>

    <!-- Loading -->
    <div v-if="loading" class="text-center py-12">
      <div class="animate-spin text-3xl mb-2">⏳</div>
      <p class="text-gray-500">正在识别公式...</p>
    </div>

    <!-- Error -->
    <div v-else-if="error" class="text-center py-12">
      <div class="text-3xl mb-2">⚠️</div>
      <p class="text-red-500">{{ error }}</p>
      <button
        class="mt-3 px-4 py-1 text-sm border rounded hover:bg-gray-50"
        @click="$emit('retry')"
      >
        重试
      </button>
    </div>

    <!-- Empty -->
    <div v-else-if="!results.length" class="text-center py-12">
      <div class="text-3xl mb-2">📭</div>
      <p class="text-gray-400">上传图片后识别结果将显示在这里</p>
    </div>

    <!-- Results list -->
    <div v-else class="space-y-4">
      <div
        v-for="(formula, i) in results"
        :key="i"
        class="border rounded-lg p-4 hover:border-blue-200 transition-colors"
      >
        <!-- Unicode display -->
        <div class="text-xl font-serif text-gray-800 break-all">
          {{ formula.unicode }}
        </div>

        <!-- LaTeX source -->
        <div class="mt-2 text-xs text-gray-400 font-mono">
          {{ formula.latex }}
        </div>

        <!-- Confidence & actions -->
        <div class="mt-3 flex items-center justify-between">
          <span
            class="text-xs px-2 py-0.5 rounded-full"
            :class="confidenceClass(formula.confidence)"
          >
            置信度: {{ (formula.confidence * 100).toFixed(1) }}%
          </span>

          <div class="flex gap-2">
            <button
              class="text-xs px-3 py-1 border rounded hover:bg-gray-50 transition-colors"
              @click="$emit('copy', formula)"
            >
              📋 复制
            </button>
            <button
              class="text-xs px-3 py-1 border rounded hover:bg-gray-50 transition-colors"
              @click="$emit('edit', formula)"
            >
              ✏️ 编辑
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  results: Array,
  loading: Boolean,
  error: String,
});

defineEmits(["copy", "edit", "retry"]);

function confidenceClass(score) {
  if (score >= 0.9) return "bg-green-100 text-green-700";
  if (score >= 0.7) return "bg-yellow-100 text-yellow-700";
  return "bg-red-100 text-red-700";
}
</script>
