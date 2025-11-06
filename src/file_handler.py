import json
import os
from typing import List, Dict

class FileHandler:
    """文件处理类 - 负责数据的保存和加载"""
    
    def save_todos(self, todos: List[Dict], filename: str) -> None:
        """保存待办事项到JSON文件"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(todos, f, ensure_ascii=False, indent=2)
        except Exception as e:
            raise Exception(f"保存文件失败: {e}")
    
    def load_todos(self, filename: str) -> List[Dict]:
        """从JSON文件加载待办事项"""
        if not os.path.exists(filename):
            raise FileNotFoundError("数据文件不存在")
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                todos = json.load(f)
                
            # 更新下一个ID
            if todos:
                max_id = max(todo.get('id', 0) for todo in todos)
                return todos, max_id + 1
            return todos, 1
            
        except json.JSONDecodeError:
            raise Exception("数据文件损坏")
        except Exception as e:
            raise Exception(f"加载文件失败: {e}")