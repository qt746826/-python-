// 菜单切换功能
function showMenu(menuId) {
    // 隐藏所有菜单内容
    document.querySelectorAll('.menu-content').forEach(menu => {
        menu.style.display = 'none';
    });
    // 显示选中的菜单
    document.getElementById(menuId).style.display = 'block';
    
    // 如果是计划列表或统计或提醒，自动加载数据
    if (menuId === 'basic-info') {
        showSubMenu('list-plans');
    } else if (menuId === 'stats') {
        loadStats();
    } else if (menuId === 'reminders') {
        loadReminders();
    }
}

// 子菜单切换功能
function showSubMenu(submenuId) {
    // 隐藏所有子菜单内容
    document.querySelectorAll('.submenu-content').forEach(submenu => {
        submenu.style.display = 'none';
    });
    // 显示选中的子菜单
    document.getElementById(submenuId).style.display = 'block';
    
    // 如果是计划列表，自动加载数据
    if (submenuId === 'list-plans') {
        loadPlans();
    }
}

// 加载计划列表
function loadPlans() {
    fetch('/api/plans')
        .then(response => response.json())
        .then(plans => {
            const plansList = document.getElementById('plans-list');
            plansList.innerHTML = '';
            
            if (plans.length === 0) {
                plansList.innerHTML = '<p>暂无计划</p>';
                return;
            }
            
            plans.forEach(plan => {
                const planItem = document.createElement('div');
                planItem.className = 'plan-item';
                planItem.innerHTML = `
                    <h4>ID: ${plan.plan_id} - ${plan.name}</h4>
                    <p>类型: ${plan.plan_type}</p>
                    <p>内容: ${plan.content}</p>
                    <p>开始时间: ${plan.start_time}</p>
                    <p>截止时间: ${plan.end_time}</p>
                    <p>优先级: <span class="priority ${plan.priority === '高' ? 'high' : plan.priority === '中' ? 'medium' : 'low'}">${plan.priority}</span></p>
                    <p>状态: <span class="status ${plan.status}">${plan.status}</span></p>
                `;
                plansList.appendChild(planItem);
            });
        })
        .catch(error => {
            console.error('加载计划失败:', error);
        });
}

// 添加计划
document.getElementById('add-plan-form')?.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const name = document.getElementById('name').value;
    const plan_type = document.getElementById('plan_type').value;
    const content = document.getElementById('content').value;
    const start_time = document.getElementById('start_time').value.replace('T', ' ');
    const end_time = document.getElementById('end_time').value.replace('T', ' ');
    const priority = document.getElementById('priority').value;
    const status = document.getElementById('status').value;
    
    fetch('/api/plans', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            name,
            plan_type,
            content,
            start_time,
            end_time,
            priority,
            status
        })
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message);
        if (data.message === '计划添加成功') {
            this.reset();
            loadPlans();
        }
    })
    .catch(error => {
        console.error('添加计划失败:', error);
        alert('添加计划失败');
    });
});

// 搜索计划
function searchPlans() {
    const keyword = document.getElementById('search-keyword').value;
    fetch(`/api/plans/search?keyword=${keyword}`)
        .then(response => response.json())
        .then(plans => {
            const searchResults = document.getElementById('search-results');
            searchResults.innerHTML = '';
            
            if (plans.length === 0) {
                searchResults.innerHTML = '<p>未找到匹配的计划</p>';
                return;
            }
            
            plans.forEach(plan => {
                const planItem = document.createElement('div');
                planItem.className = 'plan-item';
                planItem.innerHTML = `
                    <h4>ID: ${plan.plan_id} - ${plan.name}</h4>
                    <p>类型: ${plan.plan_type}</p>
                    <p>内容: ${plan.content}</p>
                    <p>开始时间: ${plan.start_time}</p>
                    <p>截止时间: ${plan.end_time}</p>
                    <p>优先级: <span class="priority ${plan.priority === '高' ? 'high' : plan.priority === '中' ? 'medium' : 'low'}">${plan.priority}</span></p>
                    <p>状态: <span class="status ${plan.status}">${plan.status}</span></p>
                `;
                searchResults.appendChild(planItem);
            });
        })
        .catch(error => {
            console.error('搜索计划失败:', error);
        });
}

// 按优先级排序
function sortPlansByPriority() {
    fetch('/api/plans/sort/priority')
        .then(response => response.json())
        .then(plans => {
            const sortedPlans = document.getElementById('sorted-plans');
            sortedPlans.innerHTML = '';
            
            if (plans.length === 0) {
                sortedPlans.innerHTML = '<p>暂无计划</p>';
                return;
            }
            
            plans.forEach(plan => {
                const planItem = document.createElement('div');
                planItem.className = 'plan-item';
                planItem.innerHTML = `
                    <h4>ID: ${plan.plan_id} - ${plan.name}</h4>
                    <p>类型: ${plan.plan_type}</p>
                    <p>内容: ${plan.content}</p>
                    <p>开始时间: ${plan.start_time}</p>
                    <p>截止时间: ${plan.end_time}</p>
                    <p>优先级: <span class="priority ${plan.priority === '高' ? 'high' : plan.priority === '中' ? 'medium' : 'low'}">${plan.priority}</span></p>
                    <p>状态: <span class="status ${plan.status}">${plan.status}</span></p>
                `;
                sortedPlans.appendChild(planItem);
            });
        })
        .catch(error => {
            console.error('排序计划失败:', error);
        });
}

// 按截止时间排序
function sortPlansByDeadline() {
    fetch('/api/plans/sort/deadline')
        .then(response => response.json())
        .then(plans => {
            const sortedPlans = document.getElementById('sorted-plans');
            sortedPlans.innerHTML = '';
            
            if (plans.length === 0) {
                sortedPlans.innerHTML = '<p>暂无计划</p>';
                return;
            }
            
            plans.forEach(plan => {
                const planItem = document.createElement('div');
                planItem.className = 'plan-item';
                planItem.innerHTML = `
                    <h4>ID: ${plan.plan_id} - ${plan.name}</h4>
                    <p>类型: ${plan.plan_type}</p>
                    <p>内容: ${plan.content}</p>
                    <p>开始时间: ${plan.start_time}</p>
                    <p>截止时间: ${plan.end_time}</p>
                    <p>优先级: <span class="priority ${plan.priority === '高' ? 'high' : plan.priority === '中' ? 'medium' : 'low'}">${plan.priority}</span></p>
                    <p>状态: <span class="status ${plan.status}">${plan.status}</span></p>
                `;
                sortedPlans.appendChild(planItem);
            });
        })
        .catch(error => {
            console.error('排序计划失败:', error);
        });
}

// 加载计划用于修改
function loadPlanForUpdate() {
    const planId = document.getElementById('update-plan-id').value;
    fetch(`/api/plans`)
        .then(response => response.json())
        .then(plans => {
            const plan = plans.find(p => p.plan_id == planId);
            if (plan) {
                document.getElementById('update-name').value = plan.name;
                document.getElementById('update-plan_type').value = plan.plan_type;
                document.getElementById('update-content').value = plan.content;
                document.getElementById('update-start_time').value = plan.start_time.replace(' ', 'T');
                document.getElementById('update-end_time').value = plan.end_time.replace(' ', 'T');
                document.getElementById('update-priority').value = plan.priority;
                document.getElementById('update-status').value = plan.status;
            } else {
                alert('未找到该计划');
            }
        })
        .catch(error => {
            console.error('加载计划失败:', error);
            alert('加载计划失败');
        });
}

// 更新计划
document.getElementById('update-plan-form')?.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const planId = document.getElementById('update-plan-id').value;
    const name = document.getElementById('update-name').value;
    const plan_type = document.getElementById('update-plan_type').value;
    const content = document.getElementById('update-content').value;
    const start_time = document.getElementById('update-start_time').value.replace('T', ' ');
    const end_time = document.getElementById('update-end_time').value.replace('T', ' ');
    const priority = document.getElementById('update-priority').value;
    const status = document.getElementById('update-status').value;
    
    const updateData = {};
    if (name) updateData.name = name;
    if (plan_type) updateData.plan_type = plan_type;
    if (content) updateData.content = content;
    if (start_time) updateData.start_time = start_time;
    if (end_time) updateData.end_time = end_time;
    if (priority) updateData.priority = priority;
    if (status) updateData.status = status;
    
    fetch(`/api/plans/${planId}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(updateData)
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message);
        if (data.message === '计划更新成功') {
            this.reset();
            document.getElementById('update-plan-id').value = '';
        }
    })
    .catch(error => {
        console.error('更新计划失败:', error);
        alert('更新计划失败');
    });
});

// 删除计划
function deletePlan() {
    const planId = document.getElementById('delete-plan-id').value;
    const deleteMessage = document.getElementById('delete-message');
    
    fetch(`/api/plans/${planId}`, {
        method: 'DELETE'
    })
    .then(response => response.json())
    .then(data => {
        deleteMessage.textContent = data.message;
        deleteMessage.className = data.message === '计划删除成功' ? 'success' : 'error';
        if (data.message === '计划删除成功') {
            document.getElementById('delete-plan-id').value = '';
        }
    })
    .catch(error => {
        console.error('删除计划失败:', error);
        deleteMessage.textContent = '删除计划失败';
        deleteMessage.className = 'error';
    });
}

// 查看计划详情
function viewPlan() {
    const planId = document.getElementById('view-plan-id').value;
    const planDetail = document.getElementById('plan-detail');
    
    fetch('/api/plans')
        .then(response => response.json())
        .then(plans => {
            const plan = plans.find(p => p.plan_id == planId);
            if (plan) {
                planDetail.innerHTML = `
                    <div class="plan-item">
                        <h4>ID: ${plan.plan_id} - ${plan.name}</h4>
                        <p>类型: ${plan.plan_type}</p>
                        <p>内容: ${plan.content}</p>
                        <p>开始时间: ${plan.start_time}</p>
                        <p>截止时间: ${plan.end_time}</p>
                        <p>优先级: <span class="priority ${plan.priority === '高' ? 'high' : plan.priority === '中' ? 'medium' : 'low'}">${plan.priority}</span></p>
                        <p>状态: <span class="status ${plan.status}">${plan.status}</span></p>
                    </div>
                `;
            } else {
                planDetail.innerHTML = '<p>未找到该计划</p>';
            }
        })
        .catch(error => {
            console.error('查看计划失败:', error);
            planDetail.innerHTML = '<p>查看计划失败</p>';
        });
}

// 加载统计信息
function loadStats() {
    fetch('/api/stats')
        .then(response => response.json())
        .then(stats => {
            const statsContent = document.getElementById('stats-content');
            statsContent.innerHTML = `
                <div class="stat-item">总计划数: ${stats.total}</div>
                <div class="stat-item">已完成计划数: ${stats.completed}</div>
                <div class="stat-item">完成率: ${stats.completion_rate.toFixed(2)}%</div>
            `;
        })
        .catch(error => {
            console.error('加载统计信息失败:', error);
        });
}

// 加载提醒信息
function loadReminders() {
    fetch('/api/reminders')
        .then(response => response.json())
        .then(reminders => {
            const remindersContent = document.getElementById('reminders-content');
            remindersContent.innerHTML = '';
            
            if (reminders.length === 0) {
                remindersContent.innerHTML = '<p>暂无提醒</p>';
                return;
            }
            
            reminders.forEach(reminder => {
                const reminderItem = document.createElement('div');
                reminderItem.className = 'reminder-item';
                reminderItem.innerHTML = `
                    <h4>${reminder.plan.name} - ${reminder.message}</h4>
                    <p>截止时间: ${reminder.plan.end_time}</p>
                    <p>优先级: ${reminder.plan.priority}</p>
                    <p>状态: ${reminder.plan.status}</p>
                `;
                remindersContent.appendChild(reminderItem);
            });
        })
        .catch(error => {
            console.error('加载提醒信息失败:', error);
        });
}

// 页面加载时默认显示计划基本信息管理菜单
window.onload = function() {
    showMenu('basic-info');
};