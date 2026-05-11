import { createRouter, createWebHistory } from 'vue-router'

import Home from '../view/Home.vue'
import Predict from '../view/Predict.vue'
import Landing from '../view/Landing.vue'

const routes = [
  {
    path: '/',
    component: Landing
  },
  {
    path: '/home',
    component: Home
  },
  {
    path: '/predict',
    component: Predict
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router