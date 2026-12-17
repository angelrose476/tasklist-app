import axios from 'axios'
// Always end with a slash, even if the .env value forgot it.
const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api/').replace(
  /\/?$/,
  '/',
)
// All token reading/writing lives here, so the rest of the app never touches localStorage.
export const tokenStorage = {
  getAccess: () => localStorage.getItem('access_token'),
  getRefresh: () => localStorage.getItem('refresh_token'),
  set(access, refresh) {
    if (access) localStorage.setItem('access_token', access)
    if (refresh) localStorage.setItem('refresh_token', refresh)
  },
  clear() {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  },
}
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: { 'Content-Type': 'application/json' },
})
// These endpoints are public: never attach a token and never try to refresh for them.
const PUBLIC_URLS = ['auth/login/', 'auth/register/', 'auth/token/refresh/'] // CHANGED
const isPublic = (url = '') => PUBLIC_URLS.some((path) => url.startsWith(path))
// 1) Add "Authorization: Bearer <token>" to every protected request.
api.interceptors.request.use((config) => {
  const token = tokenStorage.getAccess()
  if (token && !isPublic(config.url)) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})
// 2) If the access token expired (401), get a new one with the refresh token and retry once.
let refreshPromise = null
async function refreshAccessToken() {
  const refresh = tokenStorage.getRefresh()
  if (!refresh) throw new Error('No refresh token')
  // A plain axios call, so this request does not pass through our own interceptors.
  const response = await axios.post(`${API_BASE_URL}auth/token/refresh/`, { refresh }) // CHANGED
  tokenStorage.set(response.data.access, response.data.refresh)
  return response.data.access
}
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const original = error.config
    const status = error.response ? error.response.status : null
    // A wrong password on the login page is also a 401. Do not treat it as an expired token.
    if (status !== 401 || !original || original._retry || isPublic(original.url)) {
      return Promise.reject(error)
    }
    original._retry = true
    try {
      // Several requests can fail at once: they all wait for the same single refresh call.
      refreshPromise = refreshPromise || refreshAccessToken()
      const newAccess = await refreshPromise
      original.headers.Authorization = `Bearer ${newAccess}`
      return api(original)
    } catch {
      tokenStorage.clear()
      window.location.assign('/login')
      return Promise.reject(error)
    } finally {
      refreshPromise = null
    }
  },
)
export default api