#!/usr/bin/env python3
"""
基础使用示例
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo_manager import TodoManager

def demo():
    """演示基本功能"""
    print("🚀 待办事项管理器演示")
    print("-" * 30)
    
    manager = TodoManager()
    
    # 添加示例数据
    manager.add_todo("学习Python", "完成面向对象编程学习", "高")
    manager.add_todo("购买 groceries", "牛奶、鸡蛋、面包", "中")
    manager.add_todo("阅读书籍", "每天阅读30分钟", "低")
    
    # 显示所有待办事项
    manager.list_todos()
    
    # 标记第一个任务为完成
    manager.mark_completed(0)
    
    # 显示统计信息
    stats = manager.get_statistics()
    print(f"\n📊 统计信息:")
    print(f"   总计: {stats['total']}")
    print(f"   已完成: {stats['completed']}")
    print(f"   待完成: {stats['pending']}")
    print(f"   完成率: {stats['completion_rate']:.1f}%")

if __name__ == "__main__":
    demo()