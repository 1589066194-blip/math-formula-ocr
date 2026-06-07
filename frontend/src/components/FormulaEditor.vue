<template>
  <div
    class="fixed inset-0 bg-black/40 flex items-center justify-center z-50"
    @click.self="$emit('close')"
  >
    <div class="bg-white rounded-xl shadow-xl w-full max-w-lg mx-4 p-6">
      <h3 class="text-lg font-semibold mb-4">✏️ 编辑公式</h3>

      <label class="block text-sm text-gray-600 mb-1">Unicode 文本</label>
      <input
        v-model="form.unicode"
        class="w-full border rounded-lg px-3 py-2 text-lg font-serif mb-4 focus:ring-2 focus:ring-blue-400 focus:outline-none"
      />

      <label class="block text-sm text-gray-600 mb-1">LaTeX 源码</label>
      <input
        v-model="form.latex"
        class="w-full border rounded-lg px-3 py-2 font-mono text-sm mb-6 focus:ring-2 focus:ring-blue-400 focus:outline-none"
      />

      <div class="flex gap-3 justify-end">
        <button
          class="px-4 py-2 text-sm border rounded-lg hover:bg-gray-50"
          @click="$emit('close')"
        >
          取消
        </button>
        <button
          class="px-4 py-2 text-sm bg-blue-500 text-white rounded-lg hover:bg-blue-600"
          @click="$emit('save', { ...form })"
        >
          保存
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, watch } from "vue";

const props = defineProps({
  formula: Object,
});

defineEmits(["save", "close"]);

const form = reactive({ unicode: "", latex: "" });

watch(
  () => props.formula,
  (f) => {
    if (f) {
      form.unicode = f.unicode || "";
      form.latex = f.latex || "";
    }
  },
  { immediate: true }
);
</script>
