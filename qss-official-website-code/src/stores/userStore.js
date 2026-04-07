import { defineStore } from "pinia";

export const useUserStore = defineStore("user", {
  // state: 管理状态
  state: () => ({
    id: null,
    firstname: "",
    lastname: "",
    address: "",
    gender: "",
    token: "",
  }),

  // getters: 用来从state中派生出一些状态
  getters: {
    isUserLoggedIn: (state) => !!state.id, // 判断用户是否已登录
    fullName: (state) => `${state.lastname}${state.firstname}`, // 返回用户名
    userGender: (state) => (state.gender === "男" ? "先生" : "女士"), // 返回用户性别
  },

  // actions: 用来改变state的状态
  actions: {
    // 更新用户信息
    setUserInfo(userObj) {
      this.id = userObj.id;
      this.firstname = userObj.firstname;
      this.lastname = userObj.lastname;
      this.address = userObj.address;
      this.gender = userObj.gender;
      this.token = userObj.token;
    },

    // 清除用户信息
    logout() {
      this.id = null;
      this.firstname = "";
      this.lastname = "";
      this.address = "";
      this.gender = "";
      this.token = "";
    },
  },
});
