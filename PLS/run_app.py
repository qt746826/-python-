import sys
print(f'Python版本: {sys.version}')

try:
    from flask import Flask
    print('Flask导入成功')
except ImportError as e:
    print(f'Flask导入失败: {e}')
    sys.exit(1)

try:
    from backend.plan_manager import PlanManager
    print('PlanManager导入成功')
except ImportError as e:
    print(f'PlanManager导入失败: {e}')
    sys.exit(1)

print('所有模块导入成功，尝试启动Flask应用...')

# 直接导入app.py中的应用
from app import app

if __name__ == '__main__':
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except Exception as e:
        print(f'启动Flask应用失败: {e}')
        import traceback
        traceback.print_exc()