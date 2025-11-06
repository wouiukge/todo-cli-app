import json
from datetime import datetime
from typing import List, Dict, Optional

class TodoManager:
    """待办事项管理类"""
    
    def __init__(self):
        self.todos: List[Dict] = []
        self.next_id = 1
    
    def add_todo(self, title: str, description: str = "", priority: str = "中") -> Dict:
        """添加新的待办事项"""
        if not title.strip():
            raise ValueError("标题不能为空")
        
        todo = {
            "id": self.next_id,
            "title": title.strip(),
            "description": description.strip(),
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }
        
        self.todos.append(todo)
        self.next_id += 1
        
        print(f"✅ 已添加待办事项: {title}")
        return todo
    
    def list_todos(self, todos: List[Dict] = None) -> None:
        """显示待办事项列表"""
        target_todos = todos or self.todos
        
        if not target_todos:
            print("📭 没有待办事项")
            return
        
        print(f"\n📋 待办事项列表 (共 {len(target_todos)} 项)")
        print("-" * 60)
        
        for i, todo in enumerate(target_todos, 1):
            status = "✅" if todo["completed"] else "⏳"
            priority_icon = {"高": "🔴", "中": "🟡", "低": "🟢"}.get(todo["priority"], "🟡")
            
            print(f"{i}. {status} {priority_icon} {todo['title']}")
            if todo["description"]:
                print(f"   描述: {todo['description']}")
            if todo["completed"] and todo["completed_at"]:
                completed_time = datetime.fromisoformat(todo["completed_at"]).strftime("%Y-%m-%d %H:%M")
                print(f"   完成时间: {completed_time}")
            print()
    
    def mark_completed(self, index: int) -> None:
        """标记待办事项为完成状态"""
        if 0 <= index < len(self.todos):
            todo = self.todos[index]
            if not todo["completed"]:
                todo["completed"] = True
                todo["completed_at"] = datetime.now().isoformat()
                print(f"🎉 已完成: {todo['title']}")
            else:
                print("ℹ️  该项已经完成了")
        else:
            raise IndexError("待办事项不存在")
    
    def delete_todo(self, index: int) -> None:
        """删除待办事项"""
        if 0 <= index < len(self.todos):
            todo = self.todos.pop(index)
            print(f"🗑️  已删除: {todo['title']}")
        else:
            raise IndexError("待办事项不存在")
    
    def search_todos(self, keyword: str) -> None:
        """搜索待办事项"""
        if not keyword.strip():
            print("❌ 请输入搜索关键词")
            return
        
        results = []
        for todo in self.todos:
            if (keyword.lower() in todo["title"].lower() or 
                keyword.lower() in todo["description"].lower()):
                results.append(todo)
        
        if results:
            print(f"\n🔍 找到 {len(results)} 个相关待办事项:")
            self.list_todos(results)
        else:
            print("❌ 没有找到匹配的待办事项")
    
    def get_statistics(self) -> Dict:
        """获取统计信息"""
        total = len(self.todos)
        completed = sum(1 for todo in self.todos if todo["completed"])
        pending = total - completed
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "completion_rate": (completed / total * 100) if total > 0 else 0
        }