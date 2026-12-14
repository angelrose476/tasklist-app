import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'

const app = createApp(App)

// Pinia must be installed BEFORE the router, because the router guard uses a store.
app.use(createPinia())
app.use(router)

app.mount('#app')