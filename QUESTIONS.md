问题与答案

### Question 1 - AWS Lambda / Lambda 冷启动

English:

- What is a cold start and why it happens?

	A cold start occurs when a new execution environment (container) is created to run a Lambda function. It happens because the platform needs to provision resources, pull code, initialize runtime and run any global initialization logic before handling the first request.

- Mitigation strategies (at least two):

	- Provisioned Concurrency: pre-warm execution environments so requests hit already-initialized containers.
	- Reduce initialization cost: move heavy imports or expensive setup out of the global scope and into lazy/async initialization, minimize package size, and use lighter runtimes.

中文：

- 什么是冷启动，为什么会发生？

	冷启动是指为 Lambda 函数创建新的执行环境（容器）并进行启动初始化的过程。发生的原因包括平台需要分配资源、拉取代码、初始化运行时以及执行全局初始化代码，这些步骤发生在处理第一个请求之前。

- 缓解策略（至少两种）：

	- 预置并发（Provisioned Concurrency）：提前预热执行环境，使请求落在已初始化的容器上，减少延迟。
	- 降低初始化成本：将重量级导入或昂贵的初始化逻辑延迟到按需执行，减小部署包体积，选择更轻量的运行时。


### Question 2 - React 渲染 / React rendering

English:

- Root cause and fix for the provided component:

	Root cause: the component mutates the existing `jobs` array in-place and then calls `setJobs` with the same array reference. React performs a shallow comparison of state and won't detect changes when the reference is unchanged, so the component doesn't re-render.

	Fix: return a new array/object when updating state. Example:

	```jsx
	function handlePriorityChange(index, newPriority) {
		setJobs(prevJobs => {
			const next = prevJobs.map((j, i) => (i === index ? { ...j, priority: newPriority } : j));
			return next;
		});
	}
	```

中文：

- 根本原因与修复：

	根本原因：代码对 `jobs` 数组进行了原地修改，然后用相同引用调用 `setJobs`，React 做浅比较，引用未变不会触发重渲染。

	修复：在更新状态时返回新的数组或对象。例如：

	```jsx
	function handlePriorityChange(index, newPriority) {
		setJobs(prevJobs => {
			const next = prevJobs.map((j, i) => (i === index ? { ...j, priority: newPriority } : j));
			return next;
		});
	}
	```

