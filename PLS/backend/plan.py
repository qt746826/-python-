import datetime

class Plan:
    def __init__(self, plan_id, name, plan_type, content, start_time, end_time, priority, status, reminder_type='系统通知', reminder_condition_type='percentage', reminder_value=50):
        self.plan_id = plan_id
        self.name = name
        self.plan_type = plan_type
        self.content = content
        self.start_time = start_time
        self.end_time = end_time
        self.priority = priority
        self.status = status
        self.reminder_type = reminder_type
        self.reminder_condition_type = reminder_condition_type
        self.reminder_value = reminder_value
        self.last_reminded_time = None
    
    def to_dict(self):
        return {
            'plan_id': self.plan_id,
            'name': self.name,
            'plan_type': self.plan_type,
            'content': self.content,
            'start_time': self.start_time.strftime('%Y-%m-%d %H:%M:%S') if isinstance(self.start_time, datetime.datetime) else self.start_time,
            'end_time': self.end_time.strftime('%Y-%m-%d %H:%M:%S') if isinstance(self.end_time, datetime.datetime) else self.end_time,
            'priority': self.priority,
            'status': self.status,
            'reminder_type': self.reminder_type,
            'reminder_condition_type': self.reminder_condition_type,
            'reminder_value': self.reminder_value,
            'last_reminded_time': self.last_reminded_time
        }
    
    @classmethod
    def from_dict(cls, data):
        start_time = datetime.datetime.strptime(data['start_time'], '%Y-%m-%d %H:%M:%S')
        end_time = datetime.datetime.strptime(data['end_time'], '%Y-%m-%d %H:%M:%S')
        plan = cls(
            data['plan_id'],
            data['name'],
            data['plan_type'],
            data['content'],
            start_time,
            end_time,
            data['priority'],
            data['status'],
            data.get('reminder_type', '系统通知'),
            data.get('reminder_condition_type', 'percentage'),
            data.get('reminder_value', 50)
        )
        plan.last_reminded_time = data.get('last_reminded_time')
        return plan
    
    def get_time_remaining_percentage(self):
        current_time = datetime.datetime.now()
        total_duration = (self.end_time - self.start_time).total_seconds()
        remaining_duration = (self.end_time - current_time).total_seconds()
        
        if total_duration <= 0:
            return 0
        
        percentage = (remaining_duration / total_duration) * 100
        return max(0, percentage)
    
    def update_status_based_on_time(self):
        current_time = datetime.datetime.now()
        updated = False
        
        if current_time > self.end_time and self.status != '已完成':
            self.status = '已完成'
            updated = True
        elif current_time >= self.start_time and current_time <= self.end_time and self.status != '进行中':
            self.status = '进行中'
            updated = True
        elif current_time < self.start_time and self.status != '未开始':
            self.status = '未开始'
            updated = True
            
        return updated