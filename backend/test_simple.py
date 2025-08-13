#!/usr/bin/env python3
"""
简化的API测试脚本
用于验证代码结构和基本功能
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """测试所有模块导入"""
    print("🔍 测试模块导入...")
    
    try:
        from app.database import get_db, init_db, Base
        print("✅ database.py 导入成功")
    except Exception as e:
        print(f"❌ database.py 导入失败: {e}")
        return False
    
    try:
        from app.models import Todo
        print("✅ models.py 导入成功")
    except Exception as e:
        print(f"❌ models.py 导入失败: {e}")
        return False
    
    try:
        from app.schemas import TodoCreate, TodoUpdate, TodoResponse
        print("✅ schemas.py 导入成功")
    except Exception as e:
        print(f"❌ schemas.py 导入失败: {e}")
        return False
    
    try:
        from app.api.todos import router
        print("✅ todos.py 导入成功")
    except Exception as e:
        print(f"❌ todos.py 导入失败: {e}")
        return False
    
    try:
        from app.main import app
        print("✅ main.py 导入成功")
    except Exception as e:
        print(f"❌ main.py 导入失败: {e}")
        return False
    
    return True

def test_database_initialization():
    """测试数据库初始化"""
    print("\n🔍 测试数据库初始化...")
    
    try:
        from app.database import init_db
        init_db()
        print("✅ 数据库初始化成功")
        return True
    except Exception as e:
        print(f"❌ 数据库初始化失败: {e}")
        return False

def test_model_creation():
    """测试模型创建"""
    print("\n🔍 测试模型创建...")
    
    try:
        from app.models import Todo
        from app.schemas import TodoCreate
        
        # 创建测试数据
        todo_data = TodoCreate(title="测试待办事项")
        print(f"✅ 创建待办事项数据: {todo_data.title}")
        
        # 创建模型实例
        todo = Todo(title=todo_data.title)
        print(f"✅ 创建模型实例: {todo.title}")
        
        return True
    except Exception as e:
        print(f"❌ 模型创建失败: {e}")
        return False

def test_schema_validation():
    """测试模式验证"""
    print("\n🔍 测试模式验证...")
    
    try:
        from app.schemas import TodoCreate, TodoUpdate
        
        # 测试创建模式
        todo_create = TodoCreate(title="测试标题")
        print(f"✅ 创建模式验证成功: {todo_create.title}")
        
        # 测试更新模式
        todo_update = TodoUpdate(title="新标题", completed=True)
        print(f"✅ 更新模式验证成功: {todo_update.title}, {todo_update.completed}")
        
        return True
    except Exception as e:
        print(f"❌ 模式验证失败: {e}")
        return False

def test_api_routes():
    """测试API路由"""
    print("\n🔍 测试API路由...")
    
    try:
        from app.main import app
        
        # 检查路由
        routes = [route.path for route in app.routes]
        print(f"✅ 找到 {len(routes)} 个路由:")
        for route in routes:
            print(f"   - {route}")
        
        return True
    except Exception as e:
        print(f"❌ API路由测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始简化API测试...")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_database_initialization,
        test_model_creation,
        test_schema_validation,
        test_api_routes
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！代码结构正确。")
        return True
    else:
        print("❌ 部分测试失败，请检查代码。")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 