import Home from '@/view/Home.vue'
import Predict from '../view/Predict.vue'

const routes = [
  {
    path: '/',
    name: 'Landing',
    component: Home,
  },
  {
    path: '/home',
    name: 'Home',
    component: Home,
  },
  {
    path: '/predict',
    name: 'Predict',
    component: Predict,
  },
]
