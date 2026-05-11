<template>
  <div class="min-h-screen bg-gray-100">

    <Navbar />

    <div class="max-w-3xl mx-auto mt-10 bg-white p-8 rounded-2xl shadow-lg">

      <h1 class="text-3xl font-bold mb-6 text-center">
        Prediksi Penyakit Paru
      </h1>

      <!-- Upload -->
      <input
        type="file"
        @change="handleFile"
        class="mb-6 border p-2 rounded w-full"
      />

      <!-- Preview -->
      <div v-if="preview" class="mb-6 text-center">
        <h3 class="mb-3 font-semibold">Preview</h3>

        <img
          :src="preview"
          class="mx-auto rounded-xl shadow-md max-h-80"
        />
      </div>

      <!-- Button -->
      <div class="text-center">
        <button
          @click="uploadImage"
          :disabled="!file || loading"
          class="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl transition disabled:bg-gray-400"
        >
          {{ loading ? 'Processing...' : 'Prediksi' }}
        </button>
      </div>

      <!-- Result -->
      <div
        v-if="result"
        class="mt-8 p-6 bg-green-100 rounded-xl"
      >
        <h3 class="text-xl font-bold mb-3">
          Hasil Prediksi
        </h3>

        <p class="mb-2">
          <strong>Label:</strong>
          {{ result.label }}
        </p>

        <p>
          <strong>Confidence:</strong>
          {{ result.confidence }}
        </p>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Navbar from '../components/navbar.vue'

const file = ref(null)
const preview = ref(null)
const result = ref(null)
const loading = ref(false)

function handleFile(event) {
  file.value = event.target.files[0]

  if (file.value) {
    preview.value = URL.createObjectURL(file.value)
  }
}

async function uploadImage() {
  if (!file.value) return

  const formData = new FormData()
  formData.append('file', file.value)

  loading.value = true
  result.value = null

  try {
    const response = await fetch('http://127.0.0.1:8000/predict', {
      method: 'POST',
      body: formData
    })

    const data = await response.json()

    result.value = data
  } catch (error) {
    console.error(error)
    alert('Terjadi error')
  } finally {
    loading.value = false
  }
}
</script>