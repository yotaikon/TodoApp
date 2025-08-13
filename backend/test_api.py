import requests
import json
import time

# API基础URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """测试健康检查"""
    print("🔍 测试健康检查...")
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    print("✅ 健康检查通过")

def test_create_todo():
    """测试创建待办事项"""
    print("🔍 测试创建待办事项...")
    todo_data = {"title": "测试待办事项"}
    response = requests.post(f"{BASE_URL}/api/v1/todos/", json=todo_data)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert data["data"]["title"] == "测试待办事项"
    assert data["data"]["completed"] == False
    print("✅ 创建待办事项通过")
    return data["data"]["id"]

def test_get_todos():
    """测试获取待办事项列表"""
    print("🔍 测试获取待办事项列表...")
    response = requests.get(f"{BASE_URL}/api/v1/todos/")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert "data" in data
    assert "total" in data
    print(f"✅ 获取待办事项列表通过，共 {data['total']} 项")

def test_get_todos_filtered():
    """测试筛选待办事项"""
    print("🔍 测试筛选待办事项...")
    # 测试获取未完成的
    response = requests.get(f"{BASE_URL}/api/v1/todos/?status=pending")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    print("✅ 筛选未完成待办事项通过")

def test_update_todo(todo_id):
    """测试更新待办事项"""
    print("🔍 测试更新待办事项...")
    update_data = {"completed": True}
    response = requests.put(f"{BASE_URL}/api/v1/todos/{todo_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert data["data"]["completed"] == True
    print("✅ 更新待办事项通过")

def test_delete_todo(todo_id):
    """测试删除待办事项"""
    print("🔍 测试删除待办事项...")
    response = requests.delete(f"{BASE_URL}/api/v1/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert "已删除" in data["message"]
    print("✅ 删除待办事项通过")

def test_bulk_operations():
    """测试批量操作"""
    print("🔍 测试批量操作...")
    
    # 创建多个待办事项
    todos = [
        {"title": "批量测试1"},
        {"title": "批量测试2"},
        {"title": "批量测试3"}
    ]
    
    created_ids = []
    for todo in todos:
        response = requests.post(f"{BASE_URL}/api/v1/todos/", json=todo)
        created_ids.append(response.json()["data"]["id"])
    
    # 将前两个标记为完成
    for todo_id in created_ids[:2]:
        requests.put(f"{BASE_URL}/api/v1/todos/{todo_id}", json={"completed": True})
    
    # 测试删除已完成的
    response = requests.delete(f"{BASE_URL}/api/v1/todos/completed")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    print("✅ 批量删除已完成待办事项通过")
    
    # 测试删除所有
    response = requests.delete(f"{BASE_URL}/api/v1/todos/all")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    print("✅ 删除所有待办事项通过")

def run_all_tests():
    """运行所有测试"""
    print("🚀 开始API测试...")
    print("=" * 50)
    
    try:
        test_health_check()
        todo_id = test_create_todo()
        test_get_todos()
        test_get_todos_filtered()
        test_update_todo(todo_id)
        test_delete_todo(todo_id)
        test_bulk_operations()
        
        print("=" * 50)
        print("🎉 所有测试通过！")
        
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    # 等待服务器启动
    print("⏳ 等待服务器启动...")
    time.sleep(2)
    
    run_all_tests() 