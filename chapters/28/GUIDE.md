# 28 抽出一个可复用构建workflow

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：把两个build的相同实现移到build.yml。

开始前：x86与ARM构建存在重复步骤。

完成后：主文件的两个build调用同一个build.yml。

## 先理解

只抽构建这一种实现，先学清一个输入接口。

### workflow_call声明入口

source_sha和runner是调用方必须传入的字符串。

### Job层uses调用子workflow

主文件用with传值，子文件分别用于checkout和runs-on。底层编译与打包动作没换。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/28
git branch --show-current
```

预期：最后一行应是lesson/28；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/28
```

不符合预期时：分支已存在时，用git switch lesson/28回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/28/.github/workflows/ci.yml' .github/workflows/ci.yml
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/28/.github/workflows/build.yml' .github/workflows/build.yml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml .github/workflows/build.yml
git commit -m "ci: lesson 28"
git push -u origin lesson/28
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/28。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/28。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/28?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

两个目标都调用同一子文件，原来的构建与冒烟仍成功。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

只在inputs里声明runner就会自动选机器吗？

参考：不会，还要实际写runs-on: ${{ inputs.runner }}。
