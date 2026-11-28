# 17 让任务等待上游成功

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让build必须等待unit成功。

开始前：检查都在一个Job里。

完成后：任务图上unit指向build，build声明needs: unit。

## 先理解

把等待关系写进配置，不能靠YAML中的书写顺序猜。

### Job是独立执行单元

unit负责测试；此时build只用一句echo表示后续工作，下一阶段再替换为真正编译。

### needs声明依赖

没有依赖的Job可以独立开始；有needs的build通常在unit成功后才继续。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/17
git branch --show-current
```

预期：最后一行应是lesson/17；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/17
```

不符合预期时：分支已存在时，用git switch lesson/17回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/17/.github/workflows/ci.yml' .github/workflows/ci.yml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml
git commit -m "ci: lesson 17"
git push -u origin lesson/17
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/17。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/17。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/17?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

Actions任务图显示unit → build，build日志有unit succeeded。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

needs会自动把上游文件复制过来吗？

参考：不会。它先解决等待；文件交接到第25、26章再学。
