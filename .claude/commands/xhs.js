/**
 * 小红书快捷命令集
 * 用户可以通过这些命令快速执行小红书操作
 */

export default {
  name: 'xiaohongshu',
  description: '小红书操作命令集',
  commands: [
    {
      name: 'xhs-login',
      description: '登录小红书账号',
      async execute(context) {
        return {
          prompt: '请帮我登录小红书账号'
        };
      }
    },
    {
      name: 'xhs-publish',
      description: '发布小红书笔记',
      async execute(context) {
        const content = context.args.join(' ');
        return {
          prompt: `请帮我发布小红书笔记: ${content || '(请告诉我要发布的内容)'}`
        };
      }
    },
    {
      name: 'xhs-stats',
      description: '查看账号数据统计',
      async execute(context) {
        return {
          prompt: '请帮我查看小红书账号的数据统计'
        };
      }
    },
    {
      name: 'xhs-search',
      description: '搜索小红书内容',
      async execute(context) {
        const keyword = context.args.join(' ');
        return {
          prompt: `请帮我在小红书上搜索: ${keyword || '(请告诉我搜索关键词)'}`
        };
      }
    },
    {
      name: 'xhs-notes',
      description: '查看我的笔记列表',
      async execute(context) {
        return {
          prompt: '请帮我查看我发布的小红书笔记列表'
        };
      }
    },
    {
      name: 'xhs-trends',
      description: '查看热门趋势',
      async execute(context) {
        return {
          prompt: '请帮我查看小红书当前的热门趋势'
        };
      }
    }
  ]
};
