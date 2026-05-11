<template>
  <div class="min-h-screen bg-gray-100">

    <Navbar />

    <div class="flex flex-col items-center justify-center mt-24 text-center px-6">

      <h1 class="text-5xl font-bold text-gray-800 mb-6">
        Dashboard
      </h1>

      <p class="text-gray-600 text-lg max-w-2xl mb-8">
        Selamat datang di aplikasi deteksi penyakit paru berbasis AI.
      </p>

      <router-link to="/predict">
        <button class="bg-blue-600 hover:bg-blue-700 text-white px-8 py-3 rounded-xl shadow-lg transition">
          Mulai Prediksi
        </button>
      </router-link>

    </div>
  </div>
</template>

<script setup>
import Navbar from '../components/navbar.vue'
</script>