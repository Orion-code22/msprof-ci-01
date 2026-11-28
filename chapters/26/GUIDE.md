# 26 让下游只使用上游的包

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：在新的Job里验证保存下来的构建包。

开始前：GitHub已经能保存制品。

完成后：smoke在独立目录验证归档，日志显示SMOKE PASS。

## 先理解

needs负责等待，download-artifact负责文件交接，两种职责终于接起来。

### 按同名取得本次制品

smoke依赖build，并使用同一架构、run_id、run_attempt组成的名称。

### 离开源码目录再执行

smoke_artifact.py解包到临时目录，核对清单后只运行包内文件。

### 平台不只看CPU名字

系统、CPU与C++运行库都要匹配。遇到GLIBCXX版本缺失，应使用对应构建目标的运行环境。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/26
git branch --show-current
```

预期：最后一行应是lesson/26；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/26
```

不符合预期时：分支已存在时，用git switch lesson/26回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/26/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/26/smoke_artifact.py' smoke_artifact.py
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 先验证本地同一归档 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p build &&
c++ -std=c++11 summary.cpp -o build/native_sum &&
./build/native_sum
'<本地HTML教程目录>/.venv/bin/python' package_artifact.py
'<本地HTML教程目录>/.venv/bin/python' smoke_artifact.py
```

预期：末尾显示SMOKE PASS及真实manifest。

输出示意（以实际值替换占位符）：

```text
...
SMOKE PASS: <本机system、arch、source_sha>
```

不符合预期时：找不到归档时先看前一组打包结果；系统／CPU／源码版本不匹配时核对清单，不删除断言。GLIBCXX缺失时核对构建与运行环境。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml smoke_artifact.py
git commit -m "ci: lesson 26"
git push -u origin lesson/26
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/26。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/26。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/26?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

远端smoke实际成功并打印SMOKE PASS。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

为什么只在源码目录import一次不够？

参考：它可能用到旁边的源码，掩盖包里漏文件；独立目录能验证交付包。

<details><summary>AI生成的概念类比图</summary>

![概念类比](illustration.png)

</details>
