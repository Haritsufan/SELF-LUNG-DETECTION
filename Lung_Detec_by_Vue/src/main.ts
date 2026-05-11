import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import './assests/style.css'

const app = createApp(App)

app.use(router)

createApp(App)
  .use(router)
app.mount('#app')
