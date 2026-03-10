import json
import os
from datetime import datetime
from .plan import Plan

class PlanManager:
    def __init__(self, data_file='plans.json'):
        self.data_file = data_file
        self.plans = self.load_plans()
    
    def load_plans(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    plans = [Plan.from_dict(plan_data) for plan_data in data]
                    # 自动更新计划状态
                    updated = False
                    for plan in plans:
                        if plan.update_status_based_on_time():
                            updated = True
                    # 如果有计划状态更新，保存到文件
                    if updated:
                        # 直接保存更新后的计划，不赋值给self.plans
                        # 因为self.plans会在__init__中被赋值为返回值
                        with open(self.data_file, 'w', encoding='utf-8') as f:
                            json.dump([plan.to_dict() for plan in plans], f, ensure_ascii=False, indent=2)
                    return plans
            except Exception as e:
                print(f"加载计划失败: {e}")
                return []
        return []
    
    def save_plans(self):
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump([plan.to_dict() for plan in self.plans], f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存计划失败: {e}")
            return False
    
    def add_plan(self, name, plan_type, content, start_time, end_time, priority, status, reminder_type='系统通知', reminder_condition_type='percentage', reminder_value=50):
        plan_id = len(self.plans) + 1
        new_plan = Plan(plan_id, name, plan_type, content, start_time, end_time, priority, status, reminder_type, reminder_condition_type, reminder_value)
        self.plans.append(new_plan)
        return self.save_plans()
    
    def update_plan(self, plan_id, name=None, plan_type=None, content=None, start_time=None, end_time=None, priority=None, status=None, reminder_type=None, reminder_condition_type=None, reminder_value=None):
        for plan in self.plans:
            if plan.plan_id == plan_id:
                if name is not None:
                    plan.name = name
                if plan_type is not None:
                    plan.plan_type = plan_type
                if content is not None:
                    plan.content = content
                if start_time is not None:
                    plan.start_time = start_time
                if end_time is not None:
                    plan.end_time = end_time
                if priority is not None:
                    plan.priority = priority
                if status is not None:
                    plan.status = status
                if reminder_type is not None:
                    plan.reminder_type = reminder_type
                if reminder_condition_type is not None:
                    plan.reminder_condition_type = reminder_condition_type
                if reminder_value is not None:
                    plan.reminder_value = reminder_value
                return self.save_plans()
        return False
    
    def delete_plan(self, plan_id):
        self.plans = [plan for plan in self.plans if plan.plan_id != plan_id]
        return self.save_plans()
    
    def get_plan(self, plan_id):
        for plan in self.plans:
            if plan.plan_id == plan_id:
                return plan
        return None
    
    def get_all_plans(self):
        # 更新计划状态
        updated = False
        for plan in self.plans:
            if plan.update_status_based_on_time():
                updated = True
        if updated:
            self.save_plans()
        # 检查提醒
        reminders = self.get_time_reminders()
        print(f"检查到 {len(reminders)} 个提醒")
        return self.plans
    
    def search_plans(self, keyword):
        results = []
        for plan in self.plans:
            if keyword.lower() in plan.name.lower() or keyword.lower() in plan.content.lower() or keyword.lower() in plan.plan_type.lower():
                results.append(plan)
        return results
    
    def sort_plans_by_priority(self):
        priority_order = {'高': 3, '中': 2, '低': 1}
        return sorted(self.plans, key=lambda x: priority_order.get(x.priority, 0), reverse=True)
    
    def sort_plans_by_deadline(self):
        return sorted(self.plans, key=lambda x: x.end_time)
    
    def get_completion_stats(self):
        total_plans = len(self.plans)
        if total_plans == 0:
            return {'total': 0, 'completed': 0, 'completion_rate': 0}
        
        completed_plans = sum(1 for plan in self.plans if plan.status == '已完成')
        completion_rate = (completed_plans / total_plans) * 100
        
        return {
            'total': total_plans,
            'completed': completed_plans,
            'completion_rate': completion_rate
        }
    
    def get_time_reminders(self):
        reminders = []
        current_time = datetime.now()
        print(f"检查提醒，当前时间: {current_time}")
        
        for plan in self.plans:
            print(f"检查计划: {plan.name}, 状态: {plan.status}")
            # 先更新计划状态
            plan.update_status_based_on_time()
            
            # 已完成的计划不需要提醒
            if plan.status == '已完成':
                print(f"计划 {plan.name} 已完成，跳过提醒")
                continue
            
            percentage = plan.get_time_remaining_percentage()
            need_reminder = False
            reminder_message = ""
            
            # 检查是否需要提醒
            if plan.reminder_condition_type == 'percentage':
                # 剩余时间百分比提醒
                try:
                    reminder_value = float(plan.reminder_value)
                    print(f"计划 {plan.name}，剩余时间百分比: {percentage}%, 提醒值: {reminder_value}%")
                    if percentage <= reminder_value and percentage > 0:
                        need_reminder = True
                        reminder_message = f"剩余时间不足{reminder_value}%"
                        print(f"需要提醒: {reminder_message}")
                except (ValueError, TypeError):
                    # 如果转换失败，使用默认值
                    print(f"计划 {plan.name}，提醒值转换失败: {plan.reminder_value}")
                    pass
            elif plan.reminder_condition_type == 'minutes':
                # 剩余时间分钟提醒
                remaining_time = (plan.end_time - current_time).total_seconds() / 60
                try:
                    reminder_value = float(plan.reminder_value)
                    print(f"计划 {plan.name}，剩余时间: {remaining_time}分钟, 提醒值: {reminder_value}分钟")
                    if remaining_time <= reminder_value and remaining_time > 0:
                        need_reminder = True
                        reminder_message = f"剩余时间不足{reminder_value}分钟"
                        print(f"需要提醒: {reminder_message}")
                except (ValueError, TypeError):
                    # 如果转换失败，使用默认值
                    print(f"计划 {plan.name}，提醒值转换失败: {plan.reminder_value}")
                    pass
            
            # 计划超时提醒
            if percentage <= 0:
                need_reminder = True
                reminder_message = "计划已超时"
                print(f"计划 {plan.name} 已超时，需要提醒")
            
            # 检查是否已经提醒过
            if need_reminder:
                print(f"计划 {plan.name} 需要提醒，消息: {reminder_message}")
                # 即使已经提醒过，也要返回提醒，确保前端能收到
                # 但只在状态变化时保存
                if plan.last_reminded_time != reminder_message:
                    plan.last_reminded_time = reminder_message
                    self.save_plans()  # 保存提醒状态
                    print(f"更新计划 {plan.name} 的提醒状态")
                reminders.append((plan, reminder_message))
                print(f"添加提醒到列表: {plan.name} - {reminder_message}")
        print(f"返回 {len(reminders)} 个提醒")
        return reminders
    
    def clear_reminders(self):
        """清除所有提醒"""
        try:
            for plan in self.plans:
                plan.last_reminded_time = None
            return self.save_plans()
        except Exception as e:
            print(f"清除提醒失败: {e}")
            return False