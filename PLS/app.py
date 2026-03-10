from flask import Flask, request, jsonify, render_template
from datetime import datetime
from backend.plan_manager import PlanManager

app = Flask(__name__, static_folder='static', template_folder='static/templates')
plan_manager = PlanManager()

@app.route('/')
def index():
    return render_template('vue_index.html')

@app.route('/api/plans', methods=['GET'])
def get_plans():
    plans = plan_manager.get_all_plans()
    return jsonify([plan.to_dict() for plan in plans])

@app.route('/api/plans', methods=['POST'])
def add_plan():
    data = request.json
    try:
        start_time = datetime.strptime(data['start_time'], '%Y-%m-%d %H:%M:%S')
        end_time = datetime.strptime(data['end_time'], '%Y-%m-%d %H:%M:%S')
        success = plan_manager.add_plan(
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
        if success:
            return jsonify({'message': '计划添加成功'}), 201
        else:
            return jsonify({'message': '计划添加失败'}), 400
    except Exception as e:
        return jsonify({'message': f'添加失败: {str(e)}'}), 400

@app.route('/api/plans/<int:plan_id>', methods=['PUT'])
def update_plan(plan_id):
    data = request.json
    try:
        update_data = {}
        if 'start_time' in data:
            update_data['start_time'] = datetime.strptime(data['start_time'], '%Y-%m-%d %H:%M:%S')
        if 'end_time' in data:
            update_data['end_time'] = datetime.strptime(data['end_time'], '%Y-%m-%d %H:%M:%S')
        
        success = plan_manager.update_plan(
            plan_id,
            name=data.get('name'),
            plan_type=data.get('plan_type'),
            content=data.get('content'),
            start_time=update_data.get('start_time'),
            end_time=update_data.get('end_time'),
            priority=data.get('priority'),
            status=data.get('status'),
            reminder_type=data.get('reminder_type'),
            reminder_condition_type=data.get('reminder_condition_type'),
            reminder_value=data.get('reminder_value')
        )
        if success:
            return jsonify({'message': '计划更新成功'})
        else:
            return jsonify({'message': '计划更新失败'}), 404
    except Exception as e:
        return jsonify({'message': f'更新失败: {str(e)}'}), 400

@app.route('/api/plans/<int:plan_id>', methods=['DELETE'])
def delete_plan(plan_id):
    success = plan_manager.delete_plan(plan_id)
    if success:
        return jsonify({'message': '计划删除成功'})
    else:
        return jsonify({'message': '计划删除失败'}), 404

@app.route('/api/plans/search', methods=['GET'])
def search_plans():
    keyword = request.args.get('keyword', '')
    results = plan_manager.search_plans(keyword)
    return jsonify([plan.to_dict() for plan in results])

@app.route('/api/plans/sort/priority', methods=['GET'])
def sort_plans_by_priority():
    sorted_plans = plan_manager.sort_plans_by_priority()
    return jsonify([plan.to_dict() for plan in sorted_plans])

@app.route('/api/plans/sort/deadline', methods=['GET'])
def sort_plans_by_deadline():
    sorted_plans = plan_manager.sort_plans_by_deadline()
    return jsonify([plan.to_dict() for plan in sorted_plans])

@app.route('/api/stats', methods=['GET'])
def get_stats():
    stats = plan_manager.get_completion_stats()
    return jsonify(stats)

@app.route('/api/reminders', methods=['GET'])
def get_reminders():
    reminders = plan_manager.get_time_reminders()
    return jsonify([{'plan': plan.to_dict(), 'message': message} for plan, message in reminders])

@app.route('/api/reminders/clear', methods=['POST'])
def clear_reminders():
    success = plan_manager.clear_reminders()
    if success:
        return jsonify({'message': '提醒清除成功'})
    else:
        return jsonify({'message': '提醒清除失败'}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)