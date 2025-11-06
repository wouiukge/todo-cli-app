import unittest
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo_manager import TodoManager

class TestTodoManager(unittest.TestCase):
    """待办事项管理器测试类"""
    
    def setUp(self):
        """测试前初始化"""
        self.manager = TodoManager()
    
    def test_add_todo(self):
        """测试添加待办事项"""
        todo = self.manager.add_todo("测试任务", "测试描述", "高")
        
        self.assertEqual(todo["title"], "测试任务")
        self.assertEqual(todo["description"], "测试描述")
        self.assertEqual(todo["priority"], "高")
        self.assertFalse(todo["completed"])
        self.assertEqual(len(self.manager.todos), 1)
    
    def test_add_empty_title(self):
        """测试添加空标题"""
        with self.assertRaises(ValueError):
            self.manager.add_todo("")
    
    def test_mark_completed(self):
        """测试标记完成"""
        self.manager.add_todo("测试任务")
        self.manager.mark_completed(0)
        
        self.assertTrue(self.manager.todos[0]["completed"])
        self.assertIsNotNone(self.manager.todos[0]["completed_at"])
    
    def test_delete_todo(self):
        """测试删除待办事项"""
        self.manager.add_todo("任务1")
        self.manager.add_todo("任务2")
        
        self.manager.delete_todo(0)
        self.assertEqual(len(self.manager.todos), 1)
        self.assertEqual(self.manager.todos[0]["title"], "任务2")
    
    def test_search_todos(self):
        """测试搜索功能"""
        self.manager.add_todo("学习Python", "学习单元测试")
        self.manager.add_todo("写文档", "编写项目文档")
        
        # 模拟搜索输出
        import io
        from contextlib import redirect_stdout
        
        f = io.StringIO()
        with redirect_stdout(f):
            self.manager.search_todos("Python")
        
        output = f.getvalue()
        self.assertIn("学习Python", output)

if __name__ == '__main__':
    unittest.main()