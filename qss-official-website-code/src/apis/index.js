// http.js
import axios from "axios";
import qs from "qs";
import { useCookies } from "vue3-cookies";

const { cookies } = useCookies();
// 创建 Axios 实例
const service = axios.create({
  baseURL: import.meta.env.VITE_APP_API_URL || "/", // 基础 URL，根据实际情况配置
  timeout: 5000, // 请求超时时间
});

// 请求拦截器
service.interceptors.request.use(
  (config) => {
    // 发送请求前设置 token
    if (cookies.get("token")) {
      config.headers["Authorization"] = cookies.get("token");
    }
    // 根据请求类型设置请求头和数据格式
    switch (config.headers["Request-Type"]) {
      case "form": {
        // URL 编码的表单请求
        config.data = qs.stringify(config.data);
        break;
      }
      case "multipart": {
        // 文件上传请求
        // 不需要手动设置 'Content-Type'，浏览器会自动设置包括边界
        const formData = new FormData();
        if (!(config.data instanceof FormData)) {
          // 否则，手动将数据转换为 FormData
          Object.keys(config.data).forEach((key) => {
            const value = config.data[key];
            if (Array.isArray(value)) {
              // 如果值是数组，逐个添加
              value.forEach((item) => {
                formData.append(`${key}[]`, item);
              });
            } else {
              formData.append(key, value);
            }
          });
          config.data = formData;
        }
        break;
      }
      case "json":
      default:
        // 默认发送 JSON 请求
        if (
          typeof config.data === "object" &&
          !(config.data instanceof FormData)
        ) {
          config.data = JSON.stringify(config.data);
        }
        break;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
service.interceptors.response.use(
  (response) => {
    const res = response.data;
    // 根据实际情况处理响应
    if (res.code !== 200) {
      // 如果不是成功状态，根据项目需求处理
      return Promise.reject({
        code: 400,
        message: res.message || "Error",
        data: res, // 保留原始响应，方便调试
      });
    } else {
      return response;
    }
  },
  (error) => {
    // 处理 HTTP 错误
    const customError = {
      code: error.response?.status || -1,
      message: error.response?.data?.message || error.message || "网络错误",
      raw: error, // 保留原始错误，方便调试
    };
    // 抛出自定义错误对象，让页面可以捕获并展示
    return Promise.reject(customError);
  }
);

// 根据请求类型设置请求头
function getRequstType(requestType = "json") {
  if (requestType === "multipart") {
    return "multipart/form-data; charset=UTF-8";
  } else if (requestType === "form") {
    return "application/x-www-form-urlencoded; charset=UTF-8";
  } else if (requestType === "json") {
    return "application/json; charset=UTF-8";
  }
}

// get请求
function get(url, params = {}) {
  return service({
    url,
    method: "get",
    params,
  });
}

// post请求，默认是json请求，如果要修改成发送文件请求，可以传入第三个参数为multipart
function post(url, data = {}, requestType = "json") {
  return service({
    url,
    method: "post",
    data,
    headers: {
      "Content-Type": getRequstType(requestType),
    },
  });
}

// 其他类型的请求如PUT、DELETE等，可以根据需要自行添加
export { get, post };
