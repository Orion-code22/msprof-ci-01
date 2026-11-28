# 19 加一条Ruff质量检查

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让quality Job检查源码规则。

开始前：CI已经能测试行为并按文件决定执行。

完成后：quality成功时显示All checks passed!。

## 先理解

行为测试和静态规则各自提供一份必要结论。

### Ruff读取源码检查规则

本节只启用E、F规则，直接调用Ruff，不再套一个Python转发器。

### 把quality纳入构建依赖

build等待unit与quality；质量检查通过并不代替单元测试。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/19
git branch --show-current
```

预期：最后一行应是lesson/19；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/19
```

不符合预期时：分支已存在时，用git switch lesson/19回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/19/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/19/ruff.toml' ruff.toml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 本机直接跑同一检查 [终端]

```bash
cd '<本地02练习目录>'
'<本地HTML教程目录>/.venv/bin/python' -m ruff check --config ruff.toml .
```

预期：显示All checks passed!，退出0。

输出示意（以实际值替换占位符）：

```text
All checks passed!
```

不符合预期时：F401表示存在未使用导入；按文件和行号修复。No module named ruff时使用课程提供的.venv/bin/python路径。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml ruff.toml
git commit -m "ci: lesson 19"
git push -u origin lesson/19
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/19。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/19。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/19?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

quality实际运行并成功，build同时依赖unit与quality。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

Ruff通过能证明求和一定正确吗？

参考：不能，正确性还要看已有UT。
