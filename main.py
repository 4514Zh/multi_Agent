import threading
import queue
import time
import random

# 任务队列
task_queue = queue.Queue()

# 定义Agent类
class Agent(threading.Thread):
    def __init__(self, agent_id, task_queue):
        super().__init__()
        self.agent_id = agent_id
        self.task_queue = task_queue
        self.running = True

    def run(self):
        while self.running:
            try:
                task = self.task_queue.get(timeout=1)
                print(f"Agent {self.agent_id} 执行任务: {task}")
                # 模拟任务执行耗时
                time.sleep(random.uniform(0.5, 2.0))
                print(f"Agent {self.agent_id} 完成任务: {task}")
                self.task_queue.task_done()
            except queue.Empty:
                continue

    def stop(self):
        self.running = False

# 初始化任务
tasks = [f"任务{i}" for i in range(1, 21)]
for task in tasks:
    task_queue.put(task)

# 创建多个Agent
agents = [Agent(i, task_queue) for i in range(1, 4)]
for agent in agents:
    agent.start()

# 等待任务完成
try:
    task_queue.join()
finally:
    for agent in agents:
        agent.stop()
    for agent in agents:
        agent.join()

print("所有任务完成，系统退出")
