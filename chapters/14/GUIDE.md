# 14 用env保存一个配置值

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让两个地方使用同一个Python版本变量。

开始前：Python版本直接写在setup-python里。

完成后：PYTHON_VERSION既用于准备解释器，也能在Shell日志里显示。

## 先理解

重复使用的配置有一个明确来源，才容易核对。

### env提供名称与字符串值

workflow顶层的env给任务提供环境变量。本例PYTHON_VERSION写成字符串"3.11"。

### 看清谁读取变量

${{ env.PYTHON_VERSION }}由平台代入Action参数；$PYTHON_VERSION由Shell读取。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/14
git branch --show-current
```

预期：最后一行应是lesson/14；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/14
```

不符合预期时：分支已存在时，用git switch lesson/14回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/14/.github/workflows/ci.yml' .github/workflows/ci.yml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml
git commit -m "ci: lesson 14"
git push -u origin lesson/14
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/14。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/14。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/14?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

日志出现Python version=3.11，setup-python也选择3.11。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

Shell里的$PYTHON_VERSION和平台表达式是谁解释的？

参考：前者由Shell解释；${{ }}由GitHub解释。
