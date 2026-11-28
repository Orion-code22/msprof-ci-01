# 12 让CI执行仓库文件

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让远端执行profiler.py并输出20。

开始前：main只有内联echo的workflow。

完成后：本地与CI都执行同一份profiler.py。

## 先理解

第一次让CI实际读取仓库里的代码。

### 业务只有一个函数

total([12, 8])返回20，负数抛ValueError。后面测试与打包都复用它。

### checkout把源码放进工作区

Runner有机器不代表有你的文件；checkout取得文件后，run才能找到profiler.py。

### 准备解释器后再运行

setup-python选择Python 3.11；run: python3 profiler.py才是业务执行。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/12
git branch --show-current
```

预期：最后一行应是lesson/12；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/12
```

不符合预期时：分支已存在时，用git switch lesson/12回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/12/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/12/profiler.py' profiler.py
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 先在本机运行同一文件 [终端]

```bash
cd '<本地02练习目录>'
'<本地HTML教程目录>/.venv/bin/python' profiler.py
```

预期：看到total_us = 20，退出状态为0。

输出示意（以实际值替换占位符）：

```text
total_us = 20
```

不符合预期时：先进入命令指定的目录，确认对应文件已在本地。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml profiler.py
git commit -m "ci: lesson 12"
git push -u origin lesson/12
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/12。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/12。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/12?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

PR的check任务执行profiler.py，日志为total_us = 20。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

checkout与setup-python分别准备什么？

参考：前者准备源码文件，后者准备Python解释器。

<details><summary>AI生成的概念类比图</summary>

![概念类比](illustration.png)

</details>
