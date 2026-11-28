# 13 理解失败并修复同一PR

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：观察退出码1怎样让CI失败，再恢复成功。

开始前：仓库代码已经能运行。

完成后：同一个PR保留先失败、后成功两次记录。

## 先理解

CI用进程状态判断步骤成败，不能只看打印了什么。

### 0与非零是状态通道

正常命令通常返回0；exit 1明确报告失败。打印20不抵消后一个步骤的失败。

### 修复继续推原分支

新的提交会更新同一个PR并产生新运行，不需要再建一个修复PR。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/13
git branch --show-current
```

预期：最后一行应是lesson/13；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/13
```

不符合预期时：分支已存在时，用git switch lesson/13回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 复制故意失败的workflow [终端]

```bash
cd '<本地02练习目录>'
cp '<本地HTML教程目录>/steps/13/failure-ci.yml' .github/workflows/ci.yml
```

预期：复制成功无输出；这份文件的最后一步明确是exit 1。

不符合预期时：先进入命令指定的目录，确认对应文件已在本地。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml
git commit -m "ci: lesson 13"
git push -u origin lesson/13
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/13。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/13。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/13?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 5. 先观察预期的失败 [GitHub网页]

1. 打开本章PR的Mini CI运行。
2. 进入check，找到最后的exit 1步骤。

预期：前面的程序打印20；最后Step失败，日志包含exit code 1。这就是本章故意制造的结果。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 6. 在同一分支修复并推送 [终端]

```bash
cd '<本地02练习目录>'
cp '<本地HTML教程目录>/steps/13/.github/workflows/ci.yml' .github/workflows/ci.yml
git add .github/workflows/ci.yml
git commit -m "fix: restore successful step"
git push
```

预期：新提交替换exit 1为正常echo；同一个PR会出现第二次运行。

不符合预期时：先进入命令指定的目录，确认对应文件已在本地。

### 7. 核对修复后的新运行 [GitHub网页]

1. 仍在同一个PR里，打开最新提交对应的运行。

预期：最新运行Success，最后一步显示previous step succeeded。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

最新提交的运行成功，旧失败记录仍能打开。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

删掉报错文字但仍exit 1会怎样？

参考：仍失败；关键是退出码。
