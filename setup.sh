#!/bin/bash

echo "========================================"
echo "  小红书 Agent 项目"
echo "========================================"
echo
echo "这是一个基于 Claude Code 的 AI Agent 项目"
echo "使用内置的 MCP 工具,无需额外安装 Python 依赖"
echo
echo "========================================"
echo "  使用方法"
echo "========================================"
echo
echo "1. 确保已安装 Claude Code"
echo
echo "2. 在当前目录启动 Claude Code:"
echo "   cd \"$(dirname \"$0\")\""
echo "   claude-code"
echo
echo "3. 使用自然语言操作小红书:"
echo "   - \"帮我登录小红书\""
echo "   - \"查看我的账号信息\""
echo "   - \"发布一篇笔记...\""
echo "   - \"查看数据统计\""
echo
echo "4. 或使用快捷命令:"
echo "   /xhs-login    - 登录小红书"
echo "   /xhs-publish  - 发布笔记"
echo "   /xhs-stats    - 查看统计"
echo "   /xhs-search   - 搜索内容"
echo "   /xhs-notes    - 查看笔记列表"
echo "   /xhs-trends   - 查看热门趋势"
echo
echo "========================================"
echo "  可选: 登录辅助脚本"
echo "========================================"
echo
echo "如需使用简单登录脚本获取 Cookie:"
echo "   python3 scripts/login_simple.py"
echo
echo "注意: Agent 模式下通常不需要此脚本"
echo "      Agent 会直接使用浏览器工具引导登录"
echo
