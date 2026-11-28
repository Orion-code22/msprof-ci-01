# 24 把已有产物打成一个包

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：生成包含来源记录的package.tar.gz。

开始前：已经有profiler.py和原生程序。

完成后：dist/package.tar.gz包含两个程序与manifest.json。

## 先理解

下游要取得哪些文件，本章先把交付边界确定下来。

### 包里只放需要的三个文件

profiler.py、native_sum和manifest.json。没有重新实现前面的业务。

### manifest记录来源

记录system、arch与source_sha，后面核对包是不是来自本次构建。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/24
git branch --show-current
```

预期：最后一行应是lesson/24；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/24
```

不符合预期时：分支已存在时，用git switch lesson/24回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/24/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/24/package_artifact.py' package_artifact.py
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 生成本章归档 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p build &&
c++ -std=c++11 summary.cpp -o build/native_sum &&
./build/native_sum
'<本地HTML教程目录>/.venv/bin/python' package_artifact.py
tar -tzf dist/package.tar.gz
```

预期：先看到20，再看到归档路径。tar列表有profiler.py、native_sum和manifest.json。

输出示意（以实际值替换占位符）：

```text
20
已创建 dist/package.tar.gz
<实际manifest>
profiler.py
native_sum
manifest.json
```

不符合预期时：找不到build/native_sum时先确认编译成功；命令在练习仓库根目录运行。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml package_artifact.py
git commit -m "ci: lesson 24"
git push -u origin lesson/24
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/24。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/24。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/24?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

归档存在且三个文件齐全。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

本地归档存在，是否等于GitHub已经保存了它？

参考：还没有，下一章显式上传。
