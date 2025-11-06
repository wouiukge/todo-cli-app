#!/usr/bin/env python3
"""
待办事项命令行应用 - 主入口文件
"""

import sys
import os

# 添加src到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from todo_manager import TodoManager
from file_handler import FileHandler
from utils import display_welcome, display_goodbye

def main():
    """主函数"""
    display_welcome()
    
    # 初始化管理器
    manager = TodoManager()
    file_handler = FileHandler()
    
    # 加载已有数据
    filename = "todos.json"
    try:
        todos = file_handler.load_todos(filename)
        manager.todos = todos
        print(f"✅ 已加载 {len(todos)} 个待办事项")
    except FileNotFoundError:
        print("📝 开始新的待办事项列表")
    
    while True:
        print("\n" + "="*50)
        print("📋 待办事项管理器")
        print("="*50)
        print("1. 查看所有待办事项")
        print("2. 添加待办事项")
        print("3. 标记完成")
        print("4. 删除待办事项")
        print("5. 搜索待办事项")
        print("6. 保存数据")
        print("7. 退出")
        print("="*50)
        
        choice = input("请选择操作 (1-7): ").strip()
        
        try:
            if choice == '1':
                manager.list_todos()
            elif choice == '2':
                title = input("请输入待办事项标题: ").strip()
                description = input("请输入描述 (可选): ").strip()
                priority = input("请输入优先级 (高/中/低，默认为中): ").strip() or "中"
                manager.add_todo(title, description, priority)
            elif choice == '3':
                manager.list_todos()
                if manager.todos:
                    try:
                        index = int(input("请输入要标记为完成的待办事项编号: ")) - 1
                        manager.mark_completed(index)
                    except (ValueError, IndexError):
                        print("❌ 无效的编号!")
            elif choice == '4':
                manager.list_todos()
                if manager.todos:
                    try:
                        index = int(input("请输入要删除的待办事项编号: ")) - 1
                        manager.delete_todo(index)
                    except (ValueError, IndexError):
                        print("❌ 无效的编号!")
            elif choice == '5':
                keyword = input("请输入搜索关键词: ").strip()
                manager.search_todos(keyword)
            elif choice == '6':
                file_handler.save_todos(manager.todos, filename)
                print("💾 数据已保存!")
            elif choice == '7':
                # 退出前自动保存
                file_handler.save_todos(manager.todos, filename)
                display_goodbye()
                break
            else:
                print("❌ 请选择 1-7 之间的数字!")
        except Exception as e:
            print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    main()