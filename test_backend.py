import requests
import time

def test_backend():
    """测试后端服务是否正常运行"""
    base_url = "http://localhost:8000"
    
    print("正在测试后端服务...")
    
    # 测试健康检查
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("✅ 后端服务运行正常")
            print(f"健康检查响应: {response.json()}")
        else:
            print(f"❌ 健康检查失败，状态码: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到后端服务，请确保后端服务已启动")
        return False
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False
    
    # 测试API文档
    try:
        response = requests.get(f"{base_url}/docs", timeout=5)
        if response.status_code == 200:
            print("✅ API文档可访问")
        else:
            print(f"⚠️ API文档访问失败，状态码: {response.status_code}")
    except Exception as e:
        print(f"⚠️ API文档测试失败: {e}")
    
    # 测试待办事项API
    try:
        response = requests.get(f"{base_url}/api/todos/", timeout=5)
        if response.status_code == 200:
            print("✅ 待办事项API正常")
            data = response.json()
            print(f"当前待办事项数量: {data.get('total', 0)}")
        else:
            print(f"❌ 待办事项API失败，状态码: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 待办事项API测试失败: {e}")
        return False
    
    print("\n🎉 后端服务测试完成，一切正常！")
    return True

if __name__ == "__main__":
    # 等待几秒钟让服务启动
    print("等待后端服务启动...")
    time.sleep(3)
    
    success = test_backend()
    if not success:
        print("\n🔧 故障排除建议:")
        print("1. 确保后端服务已启动: cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000")
        print("2. 检查端口8000是否被占用")
        print("3. 检查Python依赖是否正确安装")
        print("4. 查看后端服务启动日志") 