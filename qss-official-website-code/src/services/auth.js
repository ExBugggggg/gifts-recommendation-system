import axios from 'axios'

// 创建 axios 实例
const api = axios.create({
  baseURL: 'http://localhost:3000/api', // 替换为您的后端 API 地址
  timeout: 5000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 登录服务
export const login = async (phone, code) => {
  try {
    const response = await api.post('/auth/login', {
      phone,
      code
    })
    if (response.data.token) {
      localStorage.setItem('user-token', response.data.token)
    }
    return response.data
  } catch (error) {
    throw error.response.data
  }
}

// 注册服务
export const register = async (userData) => {
  try {
    const response = await api.post('/auth/register', userData)
    return response.data
  } catch (error) {
    throw error.response.data
  }
}

// 发送验证码服务
export const sendVerificationCode = async (phone) => {
  try {
    const response = await api.post('/auth/send-code', { phone })
    return response.data
  } catch (error) {
    throw error.response.data
  }
}

// 请求拦截器
api.interceptors.request.use(
  config => {
    const token = localStorage.getItem('user-token')
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => response,
  error => {
    if (error.response.status === 401) {
      localStorage.removeItem('user-token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
) 