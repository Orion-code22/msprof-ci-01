# 10 放入第一份workflow

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：在PR中触发只打印一句话的CI。

开始前：已经走通过一次分支、PR、合并与同步。

完成后：PR中出现Mini CI运行；本章先保留这个PR。

## 先理解

把已经学会的Git操作用在一个最小YAML上。

### on回答什么时候跑

pull_request表示PR创建或更新时执行；branches: [main]匹配目标分支。

### jobs回答在哪里做什么

hello是任务标识；runs-on选Linux机器；steps里的run交给Shell。只打印文字，不需要checkout。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/10
git branch --show-current
```

预期：最后一行应是lesson/10；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/10
```

不符合预期时：分支已存在时，用git switch lesson/10回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/10/.github/workflows/ci.yml' .github/workflows/ci.yml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml
git commit -m "ci: lesson 10"
git push -u origin lesson/10
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/10。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/10。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/10?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

PR里出现Mini CI记录，先不要合并，下一章进入它的日志。

## 想一想

为什么这份workflow不用Python文件？

参考：它只执行内联echo，不读取业务代码。
