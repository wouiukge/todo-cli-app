import os
from datetime import datetime

def display_welcome():
    """显示欢迎信息"""
    print("🎯" * 30)
    print("           欢迎使用待办事项管理器")
    print("🎯" * 30)
    print("一个简单而强大的命令行待办事项管理工具")
    print()

def display_goodbye():
    """显示退出信息"""
    print("\n👋 感谢使用待办事项管理器!")
    print("💾 您的数据已自动保存")
    print("🎯 期待下次再见!")

def clear_screen():
    """清空屏幕"""
    os.system('cls' if os.name == 'nt' else 'clear')

def format_date(date_string: str) -> str:
    """格式化日期字符串"""
    try:
        date = datetime.fromisoformat(date_string)
        return date.strftime("%Y-%m-%d %H:%M")
    except:
        return date_string

def validate_priority(priority: str) -> bool:
    """验证优先级是否有效"""
    return priority in ["高", "中", "低"]