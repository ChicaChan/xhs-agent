# 小红书操作工作流程

本文档定义了使用小红书Agent时的具体操作流程和最佳实践。

## 1. 登录工作流

### 流程步骤
```
1. 检测登录状态
   → 访问 https://www.xiaohongshu.com/user/profile/me
   → 截图分析是否已登录

2. 如果未登录:
   a. 打开登录页面
   b. 截图显示登录选项（扫码/手机号）
   c. 提示用户选择登录方式
   d. 等待用户完成登录（120秒超时）
   e. 检测登录成功标志
   f. 保存账号信息到Memory

3. 如果已登录:
   → 继续后续操作
```

### Prompt模板
```
我需要访问您的小红书个人主页来确认登录状态。

[调用 browser_navigate("https://www.xiaohongshu.com/user/profile/me")]
[调用 browser_snapshot()]
[调用 browser_take_screenshot(name="login_check")]

[分析截图]

情况A - 未登录:
检测到需要登录。请在浏览器窗口中完成以下操作：
1. 选择登录方式（扫码登录推荐）
2. 完成登录验证

我会等待您完成登录（最多2分钟）...

[调用 browser_wait_for(text="个人主页", time=120)]

情况B - 已登录:
✓ 检测到已登录状态
用户: [从截图提取]
```

---

## 2. 查看账号信息工作流

### 流程步骤
```
1. 确保已登录
2. 访问个人主页
3. 截图整个页面
4. 提取关键信息:
   - 用户名/昵称
   - 粉丝数
   - 关注数
   - 笔记数
   - 获赞数
   - 个人简介
5. 保存到Memory
6. 格式化返回给用户
7. 关闭浏览器页面
```

### Prompt模板
```
我来帮您查看小红书账号信息。

步骤1: 访问个人主页
[browser_navigate("https://www.xiaohongshu.com/user/profile/me")]
[browser_wait_for(time=3)]

步骤2: 截图分析
[browser_take_screenshot(name="profile")]
[browser_snapshot()]

步骤3: 提取信息
[从截图中识别文字和数字]

您的小红书账号信息:
━━━━━━━━━━━━━━━━━━━━━
👤 用户名: XXX
📝 简介: XXX
━━━━━━━━━━━━━━━━━━━━━
📊 统计数据:
  • 粉丝数: XXX
  • 关注数: XXX
  • 笔记数: XXX
  • 获赞数: XXX
━━━━━━━━━━━━━━━━━━━━━

[保存到Memory]

步骤4: 关闭浏览器
[browser_close()]
✓ 信息已获取,浏览器已关闭
```

---

## 3. 发布笔记工作流

### 流程步骤
```
1. 确保已登录
2. 点击"发布"按钮
3. 选择发布类型（图文/视频）
4. 填写内容:
   - 上传图片（如果有）
   - 输入标题
   - 输入正文
   - 添加话题标签
   - 选择发布位置（可选）
5. 预览确认
6. 点击发布
7. 验证发布成功
8. 记录笔记信息到Memory
```

### Prompt模板
```
我来帮您发布笔记。

标题: {title}
内容: {content}
图片: {images}
话题: {topics}

步骤1: 打开发布页面
[browser_click("发布按钮")]
[browser_wait_for(text="发布图文")]
[browser_take_screenshot(name="publish_entry")]

步骤2: 选择发布类型
[browser_click("发布图文")]  # 或"发布视频"

步骤3: 上传图片
[如果有图片]
[browser_click("添加图片")]
[提示用户手动上传，或使用文件上传工具]

步骤4: 填写内容
[browser_click("标题输入框")]
[browser_type("标题输入框", ref="...", text="{title}")]

[browser_click("内容输入框")]
[browser_type("内容输入框", ref="...", text="{content}")]

步骤5: 添加话题
[browser_type("话题输入框", ref="...", text="#{topic}")]

步骤6: 预览确认
[browser_take_screenshot(name="preview")]

请确认以上内容无误。确认后我将点击发布按钮。

[等待用户确认]

步骤7: 发布
[browser_click("发布按钮")]
[browser_wait_for(text="发布成功")]
[browser_take_screenshot(name="published")]

✓ 笔记发布成功！

[保存到Memory:
  - 笔记ID
  - 标题
  - 发布时间
  - 话题标签
]
```

---

## 4. 搜索内容工作流

### 流程步骤
```
1. 打开小红书首页
2. 定位搜索框
3. 输入搜索关键词
4. 等待搜索结果
5. 截图并分析结果
6. 提取热门笔记信息
7. 格式化返回
```

### Prompt模板
```
我来帮您搜索"{keyword}"相关内容。

步骤1: 打开搜索
[browser_navigate("https://www.xiaohongshu.com/explore")]
[browser_click("搜索框")]

步骤2: 输入关键词
[browser_type("搜索框", ref="...", text="{keyword}")]
[browser_press_key("Enter")]

步骤3: 等待结果加载
[browser_wait_for(time=3)]
[browser_take_screenshot(name="search_results")]

步骤4: 分析结果
[从截图提取笔记信息]

搜索结果 - "{keyword}":
━━━━━━━━━━━━━━━━━━━━━

热门笔记:
1. [标题]
   👤 作者: XXX
   ❤️ 点赞: XXX
   💬 评论: XXX

2. [标题]
   ...

[需要查看更多吗？]
```

---

## 5. 查看数据统计工作流

### 流程步骤
```
1. 访问创作中心
2. 截图数据面板
3. 提取关键指标:
   - 今日数据
   - 7日数据
   - 30日数据
   - 笔记表现
4. 分析趋势
5. 保存到Memory
```

### Prompt模板
```
我来帮您查看小红书数据统计。

步骤1: 打开创作中心
[browser_navigate("https://creator.xiaohongshu.com/")]
[browser_wait_for(time=3)]

步骤2: 截图数据
[browser_take_screenshot(name="creator_stats")]

步骤3: 分析数据
[从截图提取数据]

您的小红书数据统计:
━━━━━━━━━━━━━━━━━━━━━

📈 今日数据:
  • 浏览量: XXX
  • 点赞数: XXX
  • 评论数: XXX
  • 新增粉丝: XXX

📊 近7日数据:
  • 总浏览: XXX
  • 总互动: XXX
  • 涨粉数: XXX

🏆 热门笔记:
  1. [笔记标题] - 浏览XXX
  2. ...

[保存趋势数据到Memory]
```

---

## 6. 验证码处理工作流

### 检测与处理
```
在任何操作中，如果检测到验证码:

1. 立即截图
2. 提示用户:
   "检测到验证码，请在浏览器中完成验证。
    验证方式: [滑动/点选/其他]
    我会等待您完成验证..."

3. 轮询检查验证是否完成:
   - 每5秒检查一次
   - 最多等待60秒
   - 检查页面是否继续加载

4. 验证完成后继续操作
```

### Prompt模板
```
⚠️ 检测到验证码

[browser_take_screenshot(name="captcha")]

请在浏览器窗口中完成验证:
• 验证类型: [滑动/点选/...]
• 按提示完成验证后，我会自动继续

等待中... [进度条动画]

[browser_wait_for(time=60)]

✓ 验证完成，继续操作...
```

---

## 7. 错误恢复工作流

### 常见错误处理

#### A. 页面加载失败
```
检测到页面加载失败。

尝试方案:
1. 刷新页面
[browser_navigate(current_url)]

2. 如果仍失败，检查网络
```

#### B. 元素未找到
```
无法找到目标元素，可能页面结构已更新。

尝试方案:
1. 重新截图分析
[browser_take_screenshot()]
[browser_snapshot()]

2. 尝试其他选择器
3. 提示用户手动操作
```

#### C. 操作超时
```
操作超时，可能原因:
• 网络延迟
• 页面响应慢
• 需要额外验证

建议: [具体建议]
```

---

## 8. Memory存储规范

### 创建实体
```python
# 账号实体
mcp__memory__create_entities({
  "entities": [{
    "name": "XHS_Account_用户名",
    "entityType": "XHSAccount",
    "observations": [
      "用户名: XXX",
      "粉丝数: XXX",
      "注册时间: XXX"
    ]
  }]
})

# 笔记实体
mcp__memory__create_entities({
  "entities": [{
    "name": "Note_笔记ID",
    "entityType": "Note",
    "observations": [
      "标题: XXX",
      "发布时间: XXX",
      "浏览量: XXX",
      "点赞数: XXX"
    ]
  }]
})
```

### 创建关系
```python
mcp__memory__create_relations({
  "relations": [{
    "from": "XHS_Account_用户名",
    "to": "Note_笔记ID",
    "relationType": "owns"
  }]
})
```

---

## 9. 最佳实践

### DO ✓
- 每个关键步骤都截图
- 重要操作前让用户确认
- 保存重要信息到Memory
- 提供清晰的进度反馈
- 错误时给出具体建议

### DON'T ✗
- 不要跳过用户确认
- 不要保存敏感信息
- 不要频繁刷新页面
- 不要忽略错误提示
- 不要假设页面结构不变

### 时间控制
- 页面加载: 3-5秒
- 等待用户操作: 30-120秒
- 验证码超时: 60秒
- 搜索结果加载: 3秒

### 截图命名规范
```
login_check.png       - 登录检查
profile.png          - 个人主页
publish_entry.png    - 发布入口
preview.png          - 内容预览
published.png        - 发布成功
search_results.png   - 搜索结果
creator_stats.png    - 数据统计
captcha.png          - 验证码
error_{type}.png     - 错误截图
```

---

## 10. 调试模式

开启详细日志:
```
每步操作输出:
[步骤X/Y] 操作描述
[工具] 工具名称(参数)
[结果] 操作结果
[状态] 当前页面状态
```

这样可以帮助用户理解Agent的工作过程。
