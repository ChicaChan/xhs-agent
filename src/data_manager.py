"""
数据管理模块
负责会话、缓存和媒体文件的管理
"""

import json
import time
from pathlib import Path
from typing import Optional, Dict, Any, List
import shutil


class DataManager:
    """数据管理器"""

    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.session_file = data_dir / "session.json"
        self.cache_dir = data_dir / "cache"
        self.media_dir = data_dir / "media"

        # 确保目录存在
        self.data_dir.mkdir(exist_ok=True)
        self.cache_dir.mkdir(exist_ok=True)
        self.media_dir.mkdir(exist_ok=True)

    def save_session(self, session_data: Dict[str, Any]):
        """保存会话数据"""
        session_data["last_update"] = int(time.time())
        with open(self.session_file, "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)

    def load_session(self) -> Dict[str, Any]:
        """加载会话数据"""
        if self.session_file.exists():
            with open(self.session_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def clear_session(self):
        """清除会话数据"""
        if self.session_file.exists():
            self.session_file.unlink()

    def save_cache(self, key: str, data: Any, expire: Optional[int] = None):
        """
        保存缓存

        Args:
            key: 缓存键
            data: 缓存数据
            expire: 过期时间(秒)，None表示永不过期
        """
        cache_file = self.cache_dir / f"{key}.json"
        cache_data = {
            "data": data,
            "created_at": int(time.time()),
            "expire": expire
        }

        with open(cache_file, "w", encoding="utf-8") as f:
            json.dump(cache_data, f, ensure_ascii=False, indent=2)

    def load_cache(self, key: str) -> Optional[Any]:
        """
        加载缓存

        Args:
            key: 缓存键

        Returns:
            缓存数据，如果不存在或过期返回None
        """
        cache_file = self.cache_dir / f"{key}.json"

        if not cache_file.exists():
            return None

        with open(cache_file, "r", encoding="utf-8") as f:
            cache_data = json.load(f)

        # 检查是否过期
        if cache_data.get("expire"):
            created_at = cache_data.get("created_at", 0)
            expire = cache_data.get("expire")
            if int(time.time()) - created_at > expire:
                cache_file.unlink()
                return None

        return cache_data.get("data")

    def clear_cache(self, key: Optional[str] = None):
        """
        清除缓存

        Args:
            key: 缓存键，为None则清除所有缓存
        """
        if key:
            cache_file = self.cache_dir / f"{key}.json"
            if cache_file.exists():
                cache_file.unlink()
        else:
            # 清除所有缓存
            for cache_file in self.cache_dir.glob("*.json"):
                cache_file.unlink()

    def save_media(self, filename: str, content: bytes) -> Path:
        """
        保存媒体文件

        Args:
            filename: 文件名
            content: 文件内容

        Returns:
            保存的文件路径
        """
        media_file = self.media_dir / filename

        with open(media_file, "wb") as f:
            f.write(content)

        return media_file

    def get_media_path(self, filename: str) -> Optional[Path]:
        """
        获取媒体文件路径

        Args:
            filename: 文件名

        Returns:
            文件路径，不存在返回None
        """
        media_file = self.media_dir / filename
        return media_file if media_file.exists() else None

    def list_media(self) -> List[str]:
        """列出所有媒体文件"""
        return [f.name for f in self.media_dir.glob("*") if f.is_file()]

    def delete_media(self, filename: str):
        """删除媒体文件"""
        media_file = self.media_dir / filename
        if media_file.exists():
            media_file.unlink()

    def save_note_data(self, note_id: str, note_data: Dict[str, Any]):
        """保存笔记数据到缓存"""
        self.save_cache(f"note_{note_id}", note_data, expire=3600)  # 1小时过期

    def load_note_data(self, note_id: str) -> Optional[Dict[str, Any]]:
        """从缓存加载笔记数据"""
        return self.load_cache(f"note_{note_id}")

    def save_user_data(self, user_id: str, user_data: Dict[str, Any]):
        """保存用户数据到缓存"""
        self.save_cache(f"user_{user_id}", user_data, expire=3600)  # 1小时过期

    def load_user_data(self, user_id: str) -> Optional[Dict[str, Any]]:
        """从缓存加载用户数据"""
        return self.load_cache(f"user_{user_id}")

    def get_storage_info(self) -> Dict[str, Any]:
        """获取存储信息"""
        def get_dir_size(path: Path) -> int:
            """计算目录大小"""
            total = 0
            for item in path.rglob("*"):
                if item.is_file():
                    total += item.stat().st_size
            return total

        return {
            "data_dir": str(self.data_dir),
            "cache_size_mb": round(get_dir_size(self.cache_dir) / 1024 / 1024, 2),
            "media_size_mb": round(get_dir_size(self.media_dir) / 1024 / 1024, 2),
            "cache_files": len(list(self.cache_dir.glob("*.json"))),
            "media_files": len(list(self.media_dir.glob("*")))
        }
