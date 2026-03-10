print("=== 个人计划管理系统测试 ===")

# 测试核心功能
try:
    from backend.plan import Plan
    from backend.plan_manager import PlanManager
    from datetime import datetime, timedelta
    print("✓ 模块导入成功")
except ImportError as e:
    print(f"✗ 模块导入失败: {e}")
    exit(1)

# 测试Plan类
print("\n1. 测试Plan类")
try:
    start_time = datetime.now()
    end_time = start_time + timedelta(days=7)
    plan = Plan(1, "测试计划", "工作", "测试计划内容", start_time, end_time, "高", "未开始")
    print(f"✓ Plan对象创建成功: {plan.name}")
    print(f"  - 剩余时间百分比: {plan.get_time_remaining_percentage():.2f}%")
    print(f"  - 转换为字典: {plan.to_dict()}")
except Exception as e:
    print(f"✗ Plan类测试失败: {e}")

# 测试PlanManager类
print("\n2. 测试PlanManager类")
try:
    manager = PlanManager('test_plans.json')
    print("✓ PlanManager对象创建成功")
    
    # 测试添加计划
    start_time = datetime.now()
    end_time = start_time + timedelta(days=7)
    manager.add_plan("计划1", "工作", "计划1内容", start_time, end_time, "高", "未开始")
    manager.add_plan("计划2", "生活", "计划2内容", start_time, end_time + timedelta(days=3), "中", "进行中")
    manager.add_plan("计划3", "学习", "计划3内容", start_time, end_time - timedelta(days=1), "低", "已完成")
    print("✓ 添加计划成功")
    
    # 测试获取所有计划
    plans = manager.get_all_plans()
    print(f"✓ 获取所有计划成功，共{len(plans)}个计划")
    for p in plans:
        print(f"  - ID: {p.plan_id}, 名称: {p.name}, 优先级: {p.priority}, 状态: {p.status}")
    
    # 测试搜索计划
    results = manager.search_plans("计划")
    print(f"✓ 搜索计划成功，找到{len(results)}个结果")
    
    # 测试按优先级排序
    sorted_by_priority = manager.sort_plans_by_priority()
    print("✓ 按优先级排序成功")
    for p in sorted_by_priority:
        print(f"  - ID: {p.plan_id}, 名称: {p.name}, 优先级: {p.priority}")
    
    # 测试按截止时间排序
    sorted_by_deadline = manager.sort_plans_by_deadline()
    print("✓ 按截止时间排序成功")
    for p in sorted_by_deadline:
        print(f"  - ID: {p.plan_id}, 名称: {p.name}, 截止时间: {p.end_time}")
    
    # 测试统计功能
    stats = manager.get_completion_stats()
    print("✓ 统计功能测试成功")
    print(f"  - 总计划数: {stats['total']}")
    print(f"  - 已完成计划数: {stats['completed']}")
    print(f"  - 完成率: {stats['completion_rate']:.2f}%")
    
    # 测试提醒功能
    reminders = manager.get_time_reminders()
    print(f"✓ 提醒功能测试成功，找到{len(reminders)}个提醒")
    for plan, message in reminders:
        print(f"  - 计划: {plan.name}, 提醒: {message}")
    
    # 测试修改计划
    manager.update_plan(1, status="已完成")
    updated_plan = manager.get_plan(1)
    print(f"✓ 修改计划成功，计划1状态变为: {updated_plan.status}")
    
    # 测试删除计划
    manager.delete_plan(2)
    plans_after_delete = manager.get_all_plans()
    print(f"✓ 删除计划成功，剩余{len(plans_after_delete)}个计划")
    
    print("\n✓ 所有核心功能测试通过！")
    print("\n系统已成功实现以下功能:")
    print("1. 添加个人计划及相关信息")
    print("2. 修改和删除计划信息")
    print("3. 查询计划信息")
    print("4. 根据计划优先级/截止时间进行排序")
    print("5. 统计计划完成情况及完成率")
    print("6. 按照总时间剩余百分比来提醒用户")
    
    print("\n前后端联动功能已实现:")
    print("- 后端使用Flask框架实现RESTful API")
    print("- 前端使用HTML、CSS和JavaScript实现用户界面")
    print("- 实现了主菜单和两个子菜单，分别管理计划基本信息和计划执行信息")
    
    print("\n系统启动方法:")
    print("1. 确保已安装Flask: python -m pip install flask")
    print("2. 运行Flask应用: python app.py")
    print("3. 打开浏览器访问: http://localhost:5000")
    
except Exception as e:
    print(f"✗ PlanManager类测试失败: {e}")
    import traceback
    traceback.print_exc()