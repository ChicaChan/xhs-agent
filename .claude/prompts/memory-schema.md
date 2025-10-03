# 小红书 Memory 知识图谱模板

本文档定义了小红书Agent使用的Memory知识图谱结构、实体类型、关系类型和操作模板。

## 实体类型定义

### 1. XHSAccount (小红书账号)

**描述**: 用户的小红书账号信息

**属性观察**:
```
- 用户名: {username}
- 用户ID: {user_id}
- 粉丝数: {followers_count}
- 关注数: {following_count}
- 笔记总数: {notes_count}
- 获赞总数: {total_likes}
- 个人简介: {bio}
- 注册时间: {join_date}
- 最后登录: {last_login}
- 认证状态: {verified_status}
```

**创建示例**:
```json
{
  "entities": [{
    "name": "XHS_Account_主账号",
    "entityType": "XHSAccount",
    "observations": [
      "用户名: 小红书用户123",
      "用户ID: 123abc456def",
      "粉丝数: 1250",
      "关注数: 380",
      "笔记总数: 45",
      "获赞总数: 5680",
      "个人简介: 分享生活美好瞬间",
      "注册时间: 2023-01-15",
      "最后登录: 2025-10-03",
      "认证状态: 未认证"
    ]
  }]
}
```

---

### 2. Note (笔记/作品)

**描述**: 发布的笔记内容

**属性观察**:
```
- 笔记ID: {note_id}
- 标题: {title}
- 内容摘要: {content_summary}
- 发布时间: {publish_time}
- 笔记类型: {type} (图文/视频)
- 浏览量: {views}
- 点赞数: {likes}
- 评论数: {comments}
- 收藏数: {collects}
- 分享数: {shares}
- 发布状态: {status} (已发布/草稿/审核中)
- 可见范围: {visibility} (公开/仅粉丝/私密)
```

**创建示例**:
```json
{
  "entities": [{
    "name": "Note_abc123xyz",
    "entityType": "Note",
    "observations": [
      "笔记ID: abc123xyz",
      "标题: 今日穿搭分享",
      "内容摘要: 分享一套简约风穿搭...",
      "发布时间: 2025-10-03 14:30:00",
      "笔记类型: 图文",
      "浏览量: 1250",
      "点赞数: 89",
      "评论数: 23",
      "收藏数: 45",
      "分享数: 12",
      "发布状态: 已发布",
      "可见范围: 公开"
    ]
  }]
}
```

---

### 3. Topic (话题标签)

**描述**: 笔记关联的话题标签

**属性观察**:
```
- 话题名称: {topic_name}
- 话题ID: {topic_id}
- 参与人数: {participants}
- 浏览量: {views}
- 热度指数: {heat_index}
- 创建时间: {created_at}
- 话题类型: {category}
```

**创建示例**:
```json
{
  "entities": [{
    "name": "Topic_穿搭分享",
    "entityType": "Topic",
    "observations": [
      "话题名称: #穿搭分享",
      "话题ID: topic_fashion_123",
      "参与人数: 50000+",
      "浏览量: 1000万+",
      "热度指数: 85",
      "创建时间: 2024-05-20",
      "话题类型: 时尚"
    ]
  }]
}
```

---

### 4. Stats (统计数据)

**描述**: 某时间段的数据统计

**属性观察**:
```
- 统计周期: {period} (今日/7日/30日)
- 统计日期: {date}
- 总浏览量: {total_views}
- 总点赞数: {total_likes}
- 总评论数: {total_comments}
- 总收藏数: {total_collects}
- 总分享数: {total_shares}
- 新增粉丝: {new_followers}
- 取消关注: {unfollowers}
- 互动率: {engagement_rate}
- 热门笔记: {top_notes}
```

**创建示例**:
```json
{
  "entities": [{
    "name": "Stats_2025_10_03",
    "entityType": "Stats",
    "observations": [
      "统计周期: 今日",
      "统计日期: 2025-10-03",
      "总浏览量: 3250",
      "总点赞数: 156",
      "总评论数: 45",
      "总收藏数: 78",
      "总分享数: 23",
      "新增粉丝: 12",
      "取消关注: 3",
      "互动率: 8.5%",
      "热门笔记: Note_abc123xyz(浏览1250)"
    ]
  }]
}
```

---

### 5. Operation (操作记录)

**描述**: 用户执行的操作历史

**属性观察**:
```
- 操作类型: {operation_type} (登录/发布/查看/搜索等)
- 操作时间: {timestamp}
- 操作描述: {description}
- 操作结果: {result} (成功/失败)
- 错误信息: {error_message} (如果失败)
- 相关实体: {related_entity}
```

**创建示例**:
```json
{
  "entities": [{
    "name": "Operation_publish_20251003_143000",
    "entityType": "Operation",
    "observations": [
      "操作类型: 发布笔记",
      "操作时间: 2025-10-03 14:30:00",
      "操作描述: 发布标题为'今日穿搭分享'的图文笔记",
      "操作结果: 成功",
      "相关实体: Note_abc123xyz"
    ]
  }]
}
```

---

## 关系类型定义

### owns (拥有)
- **方向**: XHSAccount → Note
- **含义**: 账号拥有笔记
- **示例**: `XHS_Account_主账号 owns Note_abc123xyz`

### tagged_with (标记为)
- **方向**: Note → Topic
- **含义**: 笔记关联话题标签
- **示例**: `Note_abc123xyz tagged_with Topic_穿搭分享`

### has_stats (具有统计)
- **方向**: Note → Stats / XHSAccount → Stats
- **含义**: 笔记或账号具有统计数据
- **示例**: `Note_abc123xyz has_stats Stats_2025_10_03`

### performed (执行)
- **方向**: XHSAccount → Operation
- **含义**: 账号执行操作
- **示例**: `XHS_Account_主账号 performed Operation_publish_20251003_143000`

### relates_to (关联)
- **方向**: Operation → Note / Operation → Stats
- **含义**: 操作关联到特定实体
- **示例**: `Operation_publish_20251003_143000 relates_to Note_abc123xyz`

---

## Memory工具调用模板

### 登录成功后保存账号信息

```javascript
// 1. 创建账号实体
mcp__memory__create_entities({
  entities: [{
    name: "XHS_Account_主账号",
    entityType: "XHSAccount",
    observations: [
      "用户名: {从页面提取}",
      "粉丝数: {从页面提取}",
      "关注数: {从页面提取}",
      "笔记总数: {从页面提取}",
      "获赞总数: {从页面提取}",
      "最后登录: {当前时间}"
    ]
  }]
})

// 2. 创建登录操作记录
mcp__memory__create_entities({
  entities: [{
    name: "Operation_login_{timestamp}",
    entityType: "Operation",
    observations: [
      "操作类型: 登录",
      "操作时间: {当前时间}",
      "操作结果: 成功"
    ]
  }]
})

// 3. 创建关系
mcp__memory__create_relations({
  relations: [{
    from: "XHS_Account_主账号",
    to: "Operation_login_{timestamp}",
    relationType: "performed"
  }]
})
```

---

### 发布笔记后保存信息

```javascript
// 1. 创建笔记实体
mcp__memory__create_entities({
  entities: [{
    name: "Note_{note_id}",
    entityType: "Note",
    observations: [
      "笔记ID: {note_id}",
      "标题: {title}",
      "内容摘要: {content_summary}",
      "发布时间: {publish_time}",
      "笔记类型: {type}",
      "发布状态: 已发布"
    ]
  }]
})

// 2. 创建话题实体(如果是新话题)
mcp__memory__create_entities({
  entities: [{
    name: "Topic_{topic_name}",
    entityType: "Topic",
    observations: [
      "话题名称: #{topic_name}"
    ]
  }]
})

// 3. 创建操作记录
mcp__memory__create_entities({
  entities: [{
    name: "Operation_publish_{timestamp}",
    entityType: "Operation",
    observations: [
      "操作类型: 发布笔记",
      "操作时间: {timestamp}",
      "操作描述: 发布标题为'{title}'的{type}笔记",
      "操作结果: 成功"
    ]
  }]
})

// 4. 创建关系
mcp__memory__create_relations({
  relations: [
    {
      from: "XHS_Account_主账号",
      to: "Note_{note_id}",
      relationType: "owns"
    },
    {
      from: "Note_{note_id}",
      to: "Topic_{topic_name}",
      relationType: "tagged_with"
    },
    {
      from: "XHS_Account_主账号",
      to: "Operation_publish_{timestamp}",
      relationType: "performed"
    },
    {
      from: "Operation_publish_{timestamp}",
      to: "Note_{note_id}",
      relationType: "relates_to"
    }
  ]
})
```

---

### 查看数据统计后保存

```javascript
// 1. 创建统计实体
mcp__memory__create_entities({
  entities: [{
    name: "Stats_{date}",
    entityType: "Stats",
    observations: [
      "统计周期: {period}",
      "统计日期: {date}",
      "总浏览量: {total_views}",
      "总点赞数: {total_likes}",
      "总评论数: {total_comments}",
      "新增粉丝: {new_followers}",
      "互动率: {engagement_rate}%"
    ]
  }]
})

// 2. 创建关系
mcp__memory__create_relations({
  relations: [{
    from: "XHS_Account_主账号",
    to: "Stats_{date}",
    relationType: "has_stats"
  }]
})

// 3. 更新笔记的统计数据
mcp__memory__add_observations({
  observations: [{
    entityName: "Note_{note_id}",
    contents: [
      "浏览量: {views} (更新于{date})",
      "点赞数: {likes} (更新于{date})",
      "评论数: {comments} (更新于{date})"
    ]
  }]
})
```

---

### 更新账号信息

```javascript
// 更新已存在的账号观察
mcp__memory__add_observations({
  observations: [{
    entityName: "XHS_Account_主账号",
    contents: [
      "粉丝数: {new_followers_count} (更新于{date})",
      "关注数: {new_following_count} (更新于{date})",
      "笔记总数: {new_notes_count} (更新于{date})",
      "获赞总数: {new_total_likes} (更新于{date})"
    ]
  }]
})
```

---

### 搜索历史笔记

```javascript
// 搜索特定话题的笔记
mcp__memory__search_nodes({
  query: "Topic_穿搭分享"
})

// 搜索特定日期的统计数据
mcp__memory__search_nodes({
  query: "Stats_2025_10"
})

// 搜索特定类型的操作
mcp__memory__search_nodes({
  query: "发布笔记"
})
```

---

### 读取完整知识图谱

```javascript
// 读取整个知识图谱
mcp__memory__read_graph()
```

---

## 使用场景示例

### 场景1: 首次登录
```
用户: "帮我登录小红书"
Agent:
1. 调用 browser_navigate 打开小红书
2. 等待用户完成登录
3. 截图分析提取账号信息
4. 调用 create_entities 创建 XHSAccount 实体
5. 调用 create_entities 创建 Operation 实体
6. 调用 create_relations 建立关系
```

### 场景2: 发布笔记
```
用户: "发布一篇笔记，标题'今日分享'，内容'...'"
Agent:
1. 检查是否已登录(search_nodes查询XHSAccount)
2. 使用browser工具发布笔记
3. 调用 create_entities 创建 Note 实体
4. 调用 create_entities 创建 Topic 实体(如果有话题)
5. 调用 create_entities 创建 Operation 实体
6. 调用 create_relations 建立所有关系
```

### 场景3: 查看数据趋势
```
用户: "查看我最近7天的数据趋势"
Agent:
1. 调用 search_nodes 查询 "Stats_2025" 获取历史统计
2. 访问创作中心获取最新数据
3. 调用 create_entities 创建新的 Stats 实体
4. 分析数据变化趋势
5. 生成数据对比报告
```

### 场景4: 分析热门笔记
```
用户: "分析我的热门笔记"
Agent:
1. 调用 search_nodes 查询所有 Note 实体
2. 按互动数据排序
3. 识别高表现笔记的共同特征(话题、类型等)
4. 通过 tagged_with 关系分析热门话题
5. 生成分析报告
```

---

## 数据维护策略

### 定期更新
- 每次登录时更新账号信息
- 每次查看统计时创建新的Stats实体
- 发布笔记后立即保存

### 数据清理
```javascript
// 删除过时的统计数据(30天前)
mcp__memory__delete_entities({
  entityNames: ["Stats_2024_09_01", "Stats_2024_09_02", ...]
})

// 删除失败的操作记录
mcp__memory__delete_observations({
  deletions: [{
    entityName: "Operation_publish_20250901_120000",
    observations: ["操作结果: 失败"]
  }]
})
```

### 关系维护
- 笔记删除时同时删除相关关系
- 账号信息更新时保留历史观察
- 定期检查孤立节点

---

## 注意事项

1. **命名规范**:
   - 实体名称使用类型前缀(如 `XHS_Account_`, `Note_`, `Topic_`)
   - 使用有意义的标识符(用户名、笔记ID、日期等)
   - 避免特殊字符和空格

2. **观察内容**:
   - 使用结构化格式 "字段: 值"
   - 包含时间戳便于追踪变化
   - 避免存储敏感信息(密码、Cookie等)

3. **关系方向**:
   - 遵循自然语义: "A owns B" 表示 A 拥有 B
   - 使用主动语态: "performed" 而非 "was_performed_by"

4. **性能考虑**:
   - 避免创建过多细粒度实体
   - 定期清理过期数据
   - 合理使用 search_nodes 而非 read_graph

5. **隐私保护**:
   - 不存储登录凭证
   - 不存储他人隐私信息
   - 仅存储操作相关的必要数据
