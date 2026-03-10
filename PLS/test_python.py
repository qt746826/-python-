print('Python环境测试成功！')
import sys
print(f'Python版本: {sys.version}')

# 测试Flask是否安装成功
try:
    import flask
    print(f'Flask版本: {flask.__version__}')
    print('Flask安装成功！')
except ImportError:
    print('Flask未安装')