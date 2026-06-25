# JobScheduler
OrbitalAI operates a platform where clients submit AI processing jobs with varying priority levels and SLA deadlines. You'll implement the core scheduling logic in Python: given a set of pending jobs and a fixed worker capacity, determine which jobs to dispatch in the current cycle, respecting priority and SLA constraints. You'll also answer two written questions about Lambda cold start behavior and React rendering.

# Sample inputs and outputs 
from scheduler_models import Job
from scheduler.scheduler import select_jobs
```python
jobs = [
    Job("job-a", priority=3, sla_deadline_ts=1000, estimated_duration_s=10),
    Job("job-b", priority=5, sla_deadline_ts=900, estimated_duration_s=5),
    Job("job-c", priority=5, sla_deadline_ts=800, estimated_duration_s=8),  # earliest deadline
    Job("job-d", priority=1, sla_deadline_ts=500, estimated_duration_s=3),   # expired
]

result = select_jobs(
    jobs,
    capacity=2,
    current_ts=600
)

print(result)
# Expected: [job-c, job-b] (job-d expired; job-b and job-c tied on priority=5, job-c wins on earlier deadline)
```
【必做任务】你的任务
编码任务 - Job 调度选择器

scheduler/models.py 定义了一个 Job 数据类，包含以下字段：

job_id（字符串）
priority（整数，数字越大代表越紧急）
sla_deadline_ts（整数，Unix 时间戳）
estimated_duration_s（整数）

scheduler/scheduler.py 中提供了一个函数骨架
## Question 1 - AWS Lambda
 
**A team deploys the following Lambda function to dispatch jobs to downstream workers:**
```python
import json
import time

WORKER_POOL = None
def _init_workers():
    # Simulates an expensive connection pool setup (~2s)
    time.sleep(2)
    return {"pool": "ready"}


def handler(event, context):
    global WORKER_POOL

    if WORKER_POOL is None:
        WORKER_POOL = _init_workers()

    jobs = json.loads(event["body"])

    # ...dispatch logic...
    return {
        "statusCode": 200,
        "body": json.dumps({"dispatched": len(jobs)})
    }
``` 
**Under a sudden traffic spike, users report p99 latency spikes of 4-6 seconds even though median latency is under 100 ms. Explain what causes this pattern and describe two strategies - one at the Lambda configuration level and one at the application code level - to reduce these latency spikes.**

English:

- What is a cold start and why it happens?

	A cold start occurs when AWS Lambda creates a new execution environment (container) to run a function. It happens because the platform must provision resources, load the function code and dependencies, initialize the runtime, and execute any global initialization logic before handling the first request.

- Mitigation strategies:

	- Use Provisioned Concurrency to keep execution environments warmed.
	- Reduce initialization cost: minimize package size, lazy-load heavy dependencies, and move expensive setup out of global scope.

中文：

- 什么是冷启动，为什么会发生？

	冷启动是指为 Lambda 函数创建新的执行环境并进行初始化的过程，会带来额外延迟。发生原因包括资源分配、代码拉取、运行时初始化和全局初始化逻辑的执行。

- 缓解策略：

	- 使用预置并发（Provisioned Concurrency）来预热执行环境。
	- 降低初始化成本：减小部署包、延迟加载重依赖、将昂贵初始化移出全局作用域。

请实现 select_jobs()，要求如下：
排除所有已经过期的 job
即：sla_deadline_ts < current_ts
在剩余 job 中，最多选择 capacity 个任务进行调度
调度规则：
优先选择 priority 更高的 job
如果 priority 相同，则选择 sla_deadline_ts 更早的 job
返回的结果必须是 调度顺序：
priority 高的在前
priority 相同按 deadline 早的在前

## 运行测试

推荐在项目根目录下、使用项目虚拟环境运行测试。常用命令：

1. 创建并激活虚拟环境（如果尚未创建）：

```bash
python -m venv .venv
source .venv/bin/activate
```

2. 安装依赖：

```bash
pip install -r requirements.txt
```

3. 运行测试：

```bash
pytest -q
```

如果你在激活虚拟环境后遇到 `ModuleNotFoundError: No module named 'scheduler'`，可以临时把项目根加入 `PYTHONPATH`：

```bash
PYTHONPATH=. .venv/bin/python -m pytest -q
```
或者直接指定解释器运行（我在某些环境使用）：

```bash
/usr/local/python/3.12.1/bin/python -m pytest -q
```

这两种做法都能让 Python 在运行测试时找到本仓库中的 `scheduler` 包。

## Question 2 - React

A frontend engineer wrote this component to let users configure AI job priorities:

```jsx
function PriorityConfigurator({ initialJobs }) {
	const [jobs, setJobs] = useState(initialJobs);

	function handlePriorityChange(index, newPriority) {
		jobs[index].priority = newPriority;
		setJobs(jobs);
	}

	return (
		<ul>
			{jobs.map((job, i) => (
				<li key={job.job_id}>
					{job.job_id}
					<input
						type="number"
						defaultValue={job.priority}
						onChange={e => handlePriorityChange(i, Number(e.target.value))}
					/>
				</li>
			))}
		</ul>
	);
}
```

The component doesn't re-render when a user changes a priority value. Identify the root cause and show the corrected `handlePriorityChange` implementation.

Answer:

- Root cause: the code mutates the existing `jobs` array in-place and then calls `setJobs` with the same array reference. React does a shallow comparison of state and won't detect a change when the reference is unchanged, so the component doesn't re-render.

- Corrected `handlePriorityChange` (create a new array/object instead of mutating):

```jsx
function handlePriorityChange(index, newPriority) {
	setJobs(prevJobs => {
		const next = prevJobs.map((j, i) => (i === index ? { ...j, priority: newPriority } : j));
		return next;
	});
}
```

This version returns a new array instance with an updated job object, ensuring React sees state has changed and triggers a re-render.

中文答案：

- 根本原因：代码对现有的 `jobs` 数组进行了原地（in-place）修改，然后用相同的数组引用调用 `setJobs`。React 对状态做的是浅比较（shallow comparison），当引用未改变时不会察觉到变化，因此不会触发重新渲染。

- 修正后的 `handlePriorityChange`（不要原地修改数组/对象，返回新的数组或对象）：

```jsx
function handlePriorityChange(index, newPriority) {
	setJobs(prevJobs => {
		const next = prevJobs.map((j, i) => (i === index ? { ...j, priority: newPriority } : j));
		return next;
	});
}
```


