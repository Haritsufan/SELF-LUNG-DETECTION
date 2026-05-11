<template>
  <nav class="w-full bg-gray-900 text-white shadow-md">
    <div class="max-w-6xl mx-auto px-6 py-4 flex justify-between items-center">

      <h1 class="text-xl font-bold">
        Lung Detection
      </h1>

      <div class="space-x-4">
        <router-link to="/">
          <button class="px-4 py-2 rounded-lg hover:bg-gray-700 transition">
            Home
          </button>
        </router-link>

        <router-link to="/predict">
          <button class="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 transition">
            Predict
          </button>
        </router-link>
      </div>
    </div>
  </nav>
</template>