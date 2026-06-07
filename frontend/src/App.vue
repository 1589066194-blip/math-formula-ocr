<template>
  <div class="max-w-4xl mx-auto px-4 py-8">
    <!-- Header -->
    <header class="text-center mb-8">
      <h1 class="text-3xl font-bold text-gray-800">📐 Math Formula OCR</h1>
      <p class="text-gray-500 mt-2">
        上传图片，自动识别数学公式，输出可编辑文本
      </p>
    </header>

    <!-- Main content -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <div>
        <UploadArea
          :image="previewImage"
          :loading="loading"
          @upload="handleUpload"
          @clear="handleClear"
        />
      </div>
      <div>
        <FormulaResult
          :results="results"
          :loading="loading"
          :error="error"
          @edit="handleEdit"
          @copy="handleCopy"
          @retry="handleRetry"
        />
      </div>
    </div>

    <!-- Editor modal -->
    <FormulaEditor
      v-if="editingFormula"
      :formula="editingFormula"
      @save="handleSaveEdit"
      @close="editingFormula = null"
    />

    <!-- Footer -->
    <footer class="text-center mt-12 text-gray-400 text-sm">
      <p>支持 PNG / JPG / WEBP · 最大 10MB · 印刷体数学公式识别</p>
    </footer>
  </div>
</template>

<script setup>
import { ref } from "vue";
import UploadArea from "./components/UploadArea.vue";
import FormulaResult from "./components/FormulaResult.vue";
import FormulaEditor from "./components/FormulaEditor.vue";

const previewImage = ref(null);
const results = ref([]);
const loading = ref(false);
const error = ref(null);
const editingFormula = ref(null);

const API_BASE = window.location.origin;

async function handleUpload(file) {
  loading.value = true;
  error.value = null;
  results.value = [];

  const reader = new FileReader();
  reader.onload = (e) => {
    previewImage.value = e.target.result;
  };
  reader.readAsDataURL(file);

  try {
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch(`${API_BASE}/api/recognize`, {
      method: "POST",
      body: formData,
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || "识别失败");
    }

    const data = await res.json();
    results.value = data.results || [];
    if (results.value.length === 0) {
      error.value = "未在图片中检测到数学公式";
    }
  } catch (e) {
    error.value = e.message || "网络错误，请检查后端服务是否启动";
  } finally {
    loading.value = false;
  }
}

function handleClear() {
  previewImage.value = null;
  results.value = [];
  error.value = null;
}

function handleEdit(formula) {
  editingFormula.value = { ...formula };
}

function handleSaveEdit(updated) {
  const idx = results.value.findIndex(
    (r) => r.latex === editingFormula.value.latex
  );
  if (idx !== -1) {
    results.value[idx].unicode = updated.unicode;
    results.value[idx].latex = updated.latex;
  }
  editingFormula.value = null;
}

async function handleCopy(formula) {
  try {
    await navigator.clipboard.writeText(formula.unicode);
  } catch {
    const el = document.createElement("textarea");
    el.value = formula.unicode;
    document.body.appendChild(el);
    el.select();
    document.execCommand("copy");
    document.body.removeChild(el);
  }
}

function handleRetry() {
  error.value = null;
}
</script>
