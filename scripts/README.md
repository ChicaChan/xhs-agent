# 测试脚本说明

## test_login.py - 登录功能测试

独立测试登录功能的脚本。

### 使用方法

```bash
# Windows
python scripts\test_login.py

# Linux/Mac
python scripts/test_login.py
```

### 功能说明

1. 自动打开浏览器并导航到小红书
2. 等待用户在浏览器中完成登录
3. 自动检测登录成功
4. 提取并保存Cookie到 `data/session.json`
5. 显示登录结果

### 注意事项

- 需要先安装依赖: `pip install -r mcp-server/requirements.txt`
- 需要安装Playwright浏览器: `python -m playwright install chromium`
- 登录超时时间为5分钟
- 可以使用扫码登录或其他任何登录方式

### 常见问题

**Q: 浏览器没有打开？**
A: 确认已安装Playwright浏览器: `python -m playwright install chromium`

**Q: 登录超时？**
A: 默认超时5分钟，如果需要更长时间，可以修改脚本中的timeout参数

**Q: Cookie保存在哪里？**
A: 保存在 `data/session.json` 文件中
