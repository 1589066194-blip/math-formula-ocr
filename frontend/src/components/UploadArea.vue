<template>
  <div class="bg-white rounded-lg shadow p-6">
    <h2 class="text-lg font-semibold mb-4">📤 上传图片</h2>

    <div
      class="border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors"
      :class="[
        isDragging
          ? 'border-blue-400 bg-blue-50'
          : 'border-gray-300 hover:border-gray-400',
        image ? 'pb-4' : 'py-16',
      ]"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="isDragging = false"
      @drop.prevent="handleDrop"
      @click="triggerFileInput"
    >
      <input
        ref="fileInput"
        type="file"
        accept="image/png,image/jpeg,image/jpg,image/webp"
        class="hidden"
        @change="handleFileSelect"
      />

      <div v-if="image">
        <img :src="image" alt="Preview" class="max-h-64 mx-auto rounded" />
      </div>

      <div v-else>
        <div class="text-4xl mb-2">📁</div>
        <p class="text-gray-600">拖拽图片到此处，或点击上传</p>
        <p class="text-gray-400 text-sm mt-1">
          支持 PNG / JPG / WEBP，最大 10MB
        </p>
      </div>
    </div>

    <p class="text-gray-400 text-xs mt-3 text-center">
      💡 也可以直接 Ctrl+V 粘贴剪贴板中的截图
    </p>

    <button
      v-if="image && !loading"
      class="mt-4 w-full py-2 text-sm text-gray-500 hover:text-red-500 transition-colors"
      @click="$emit('clear')"
    >
      清除图片
    </button>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from "vue";

defineProps({
  image: String,
  loading: Boolean,
});

const emit = defineEmits(["upload", "clear"]);

const fileInput = ref(null);
const isDragging = ref(false);

function triggerFileInput() {
  fileInput.value?.click();
}

function handleFileSelect(e) {
  const file = e.target.files[0];
  if (file) emit("upload", file);
}

function handleDrop(e) {
  isDragging.value = false;
  const file = e.dataTransfer.files[0];
  if (file) emit("upload", file);
}

function handlePaste(e) {
  const items = e.clipboardData?.items;
  if (!items) return;
  for (const item of items) {
    if (item.type.startsWith("image/")) {
      const file = item.getAsFile();
      emit("upload", file);
      break;
    }
  }
}

onMounted(() => {
  document.addEventListener("paste", handlePaste);
});

onUnmounted(() => {
  document.removeEventListener("paste", handlePaste);
});
</script>
