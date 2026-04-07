// 用户信息示例数据
export const userInfo = {
  id: 1,
  username: 'admin',
  nickname: '管理员',
  avatar: '/images/avatar.png',
  role: 'admin',
  permissions: ['read', 'write', 'delete'],
  lastLoginTime: '2024-03-20 10:00:00'
}

// 新闻/文章列表示例数据
export const newsList = [
  {
    id: 1,
    title: '公司最新动态',
    content: '这是一条示例新闻内容...',
    publishTime: '2024-03-20',
    author: '管理员',
    views: 1000,
    category: '公司新闻'
  },
  {
    id: 2,
    title: '行业资讯',
    content: '这是一条行业资讯内容...',
    publishTime: '2024-03-19',
    author: '编辑',
    views: 800,
    category: '行业动态'
  }
]

// 统计数据示例
export const statistics = {
  totalUsers: 1000,
  activeUsers: 800,
  totalArticles: 500,
  todayViews: 2000,
  monthlyViews: 50000
}

// 网站配置信息
export const siteConfig = {
  siteName: '示例网站',
  siteDescription: '这是一个示例网站的描述',
  contactEmail: 'contact@example.com',
  contactPhone: '400-123-4567',
  socialMedia: {
    weibo: 'https://weibo.com/example',
    wechat: 'example_wechat',
    twitter: 'https://twitter.com/example'
  },
  footerLinks: [
    { name: '关于我们', url: '/about' },
    { name: '联系我们', url: '/contact' },
    { name: '隐私政策', url: '/privacy' }
  ]
}

// 轮播图数据
export const carouselData = [
  {
    id: 1,
    imageUrl: '/images/banner1.jpg',
    title: '轮播图1',
    link: '/news/1'
  },
  {
    id: 2,
    imageUrl: '/images/banner2.jpg',
    title: '轮播图2',
    link: '/news/2'
  }
]

// 产品列表数据
export const productList = [
  {
    id: 1,
    name: '产品1',
    description: '产品1的详细描述',
    price: 999,
    image: '/images/product1.jpg',
    category: '电子产品'
  },
  {
    id: 2,
    name: '产品2',
    description: '产品2的详细描述',
    price: 1999,
    image: '/images/product2.jpg',
    category: '电子产品'
  }
] 