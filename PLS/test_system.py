from backend.plan import Plan
from backend.plan_manager import PlanManager
from datetime import datetime, timedelta

# 测试Plan类
print("测试Plan类...")
start_time = datetime.now()
end_time = start_time + timedelta(days=7)
plan = Plan(1, "测试计划", "工作", "测试计划内容", start_time, end_time, "高", "未开始")
print(f"计划ID: {plan.plan_id}")
print(f"计划名称: {plan.name}")
print(f"计划类型: {plan.plan_type}")
print(f"计划内容: {plan.content}")
print(f"开始时间: {plan.start_time}")
print(f"截止时间: {plan.end_time}")
print(f"优先级: {plan.priority}")
print(f"状态: {plan.status}")
print(f"剩余时间百分比: {plan.get_time_remaining_percentage():.2f}%")
print("Plan类测试完成\n")

# 测试PlanManager类
print("测试PlanManager类...")
manager = PlanManager('test_plans.json')

# 测试添加计划
print("测试添加计划...")
manager.add_plan("计划1", "工作", "计划1内容", start_time, end_time, "高", "未开始")
manager.add_plan("计划2", "生活", "计划2内容", start_time, end_time + timedelta(days=3), "中", "进行中")
manager.add_plan("计划3", "学习", "计划3内容", start_time, end_time - timedelta(days=1), "低", "已完成")

# 测试获取所有计划
print("测试获取所有计划...")
plans = manager.get_all_plans()
for p in plans:
    print(f"ID: {p.plan_id}, 名称: {p.name}, 优先级: {p.priority}, 状态: {p.status}")

# 测试搜索计划
print("测试搜索计划...")
results = manager.search_plans("计划")
print(f"搜索结果数量: {len(results)}")

# 测试按优先级排序
print("测试按优先级排序...")
sorted_by_priority = manager.sort_plans_by_priority()
for p in sorted_by_priority:
    print(f"ID: {p.plan_id}, 名称: {p.name}, 优先级: {p.priority}")

# 测试按截止时间排序
print("测试按截止时间排序...")
sorted_by_deadline = manager.sort_plans_by_deadline()
for p in sorted_by_deadline:
    print(f"ID: {p.plan_id}, 名称: {p.name}, 截止时间: {p.end_time}")

# 测试统计功能
print("测试统计功能...")
stats = manager.get_completion_stats()
print(f"总计划数: {stats['total']}")
print(f"已完成计划数: {stats['completed']}")
print(f"完成率: {stats['completion_rate']:.2f}%")

# 测试提醒功能
print("测试提醒功能...")
reminders = manager.get_time_reminders()
print(f"提醒数量: {len(reminders)}")
for plan, message in reminders:
    print(f"计划: {plan.name}, 提醒: {message}")

# 测试修改计划
print("测试修改计划...")
manager.update_plan(1, status="已完成")
updated_plan = manager.get_plan(1)
print(f"修改后计划1状态: {updated_plan.status}")

# 测试删除计划
print("测试删除计划...")
manager.delete_plan(2)
plans_after_delete = manager.get_all_plans()
print(f"删除后计划数量: {len(plans_after_delete)}")

print("\n所有测试完成！")