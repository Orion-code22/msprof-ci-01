# 23 真正编译一个C++程序

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：把summary.cpp编译为能输出20的程序。

开始前：build Job目前只打印占位文字。

完成后：build/native_sum实际存在，执行输出20。

## 先理解

给构建任务换上一个可观察的真实产物。

### 源文件与产物分开

summary.cpp是源码，build/native_sum是编译器生成的可执行文件。

### 三条命令有输入与输出

mkdir准备目录，c++的-o指定输出，./build/native_sum执行新程序。&&让编译失败时不继续使用旧产物。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/23
git branch --show-current
```

预期：最后一行应是lesson/23；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/23
```

不符合预期时：分支已存在时，用git switch lesson/23回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/23/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/23/summary.cpp' summary.cpp
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 在本机编译并执行 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p build &&
c++ -std=c++11 summary.cpp -o build/native_sum &&
./build/native_sum
```

预期：mkdir和编译成功通常无输出，最后执行程序时显示20。

输出示意（以实际值替换占位符）：

```text
20
```

不符合预期时：缺少c++时先准备系统编译器；error指向summary.cpp时先修第一处语法错误。跨平台执行错误则核对系统、CPU与运行库。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml summary.cpp
git commit -m "ci: lesson 23"
git push -u origin lesson/23
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/23。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/23。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/23?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

本机和CI都生成并运行native_sum，输出20。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

只看到文件存在就能证明本次构建成功吗？

参考：不够，可能是旧文件；还要看本次编译状态并运行新产物。
