"""
简化版登录脚本 - 无emoji版本
"""

import sys
import asyncio
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 设置输出编码
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.async_api import async_playwright


async def auto_login_simple():
    """简化版自动登录"""
    data_dir = project_root / "data"
    data_dir.mkdir(exist_ok=True)
    session_file = data_dir / "session.json"

    print("="*60)
    print("小红书自动登录")
    print("="*60)
    print(f"数据目录: {data_dir}")
    print(f"Session文件: {session_file}")
    print()

    playwright = None
    browser = None

    try:
        print("[1/5] 启动浏览器...")
        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )

        print("[2/5] 创建浏览器上下文...")
        context = await browser.new_context(
            viewport={'width': 1280, 'height': 800},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )

        print("[3/5] 打开小红书页面...")
        page = await context.new_page()
        await page.goto("https://www.xiaohongshu.com/explore")

        print()
        print("="*60)
        print("请在浏览器窗口中完成登录")
        print("支持: 扫码登录 / 手机号登录 / 其他方式")
        print("等待登录... (超时5分钟)")
        print("="*60)
        print()

        print("[4/5] 等待登录成功...")
        # 等待登录成功
        start_time = asyncio.get_event_loop().time()
        timeout = 300

        while asyncio.get_event_loop().time() - start_time < timeout:
            current_url = page.url

            # 检查URL
            if "/explore" in current_url and "login" not in current_url.lower():
                try:
                    await page.wait_for_selector('img[class*="avatar"]', timeout=3000, state="visible")
                    print("检测到登录成功!")
                    await asyncio.sleep(2)
                    break
                except:
                    pass

            # 检查Cookie
            cookies = await context.cookies()
            important_cookies = ['web_session', 'customer-sso-sid', 'a1']
            if any(c['name'] in important_cookies for c in cookies):
                print("检测到登录Cookie!")
                await asyncio.sleep(2)
                break

            await asyncio.sleep(1)
        else:
            print("登录超时!")
            return False

        print("[5/5] 保存Session...")
        cookies = await context.cookies()

        import json
        session_data = {
            "cookies": cookies,
            "login_time": asyncio.get_event_loop().time()
        }

        with open(session_file, "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)

        print()
        print("="*60)
        print("登录成功!")
        print(f"Cookie数量: {len(cookies)}")
        print(f"Session已保存到: {session_file}")
        print("="*60)

        return True

    except Exception as e:
        print(f"错误: {e}")
        return False

    finally:
        if browser:
            await browser.close()
        if playwright:
            await playwright.stop()


if __name__ == "__main__":
    try:
        result = asyncio.run(auto_login_simple())
        if result:
            print("\n现在可以使用Claude Code操作小红书了!")
        else:
            print("\n登录失败，请重试")
    except KeyboardInterrupt:
        print("\n\n用户取消登录")
