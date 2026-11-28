# 20 把已有检查放进pre-commit

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：用一个hook调度已经跑过的Ruff。

开始前：直接Ruff检查已经通过。

完成后：pre-commit输出Ruff check ... Passed。

## 先理解

理解原仓库pre-commit时，先认清它是在调度hooks。

### 配置描述调哪项检查

这个本地hook仍执行python3 -m ruff，规则和业务代码都没换。

### 在Git仓库里运行

pre-commit需要仓库上下文。本节只接入这个已有检查，不增加其他扫描服务。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/20
git branch --show-current
```

预期：最后一行应是lesson/20；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/20
```

不符合预期时：分支已存在时，用git switch lesson/20回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/20/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/20/.pre-commit-config.yaml' .pre-commit-config.yaml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 在练习仓库运行hook [终端]

```bash
cd '<本地02练习目录>'
source '<本地HTML教程目录>/.venv/bin/activate'
pre-commit run --all-files
```

预期：Ruff check一行显示Passed。

输出示意（以实际值替换占位符）：

```text
Ruff check................................................Passed
```

不符合预期时：not in a Git repository时先确认已cd到练习仓库；Failed时继续读该hook下面的具体Ruff规则，不跳过hook。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml .pre-commit-config.yaml
git commit -m "ci: lesson 20"
git push -u origin lesson/20
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/20。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/20。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/20?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

本机和CI的pre-commit都执行同一hook并通过。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

pre-commit是不是又一种求和测试？

参考：不是。它负责调度检查，本节调的就是上一章Ruff。
