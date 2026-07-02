export const VIDEO_OUTLINES = {
  'Selenium环境搭建与Hello World': ['Python环境准备与pip安装', '下载ChromeDriver与配置PATH', '安装Selenium库', '编写第一个自动化脚本', '打开浏览器访问百度', '元素定位初体验', '常见错误排查'],
  '八大元素定位方法详解': ['ID定位详解与实战', 'Name定位详解', 'ClassName定位', 'TagName定位', 'LinkText与PartialLinkText', 'CSS Selector基础语法', 'CSS组合选择器', '定位策略总结与最佳实践'],
}

export function getVideoOutline(title) {
  return VIDEO_OUTLINES[title] || ['课程介绍', '核心概念讲解', '代码实战演示', '常见问题解答', '课程总结']
}

export function parseVideoDuration(durationStr) {
  const match = String(durationStr || '').match(/(\d+):(\d+)/)
  return match ? parseInt(match[1]) * 60 + parseInt(match[2]) : 1800
}
