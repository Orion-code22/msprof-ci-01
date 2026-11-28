# 16 加入第一个单元测试文件

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让CI自动判断total的行为是否符合约定。

开始前：profiler.py已经固定输出20。

完成后：unittest运行4个已有约定的用例并显示OK。

## 先理解

自动比较预期与实际，才能发现“程序运行了但算错”的情况。

### 测试同一个函数

测试文件导入profiler.total，没有另写一份求和逻辑。

### 四个输入对应四个约定

正常求和、空列表、零与负数分别检查总和、空值、合法零和无效输入。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/16
git branch --show-current
```

预期：最后一行应是lesson/16；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/16
```

不符合预期时：分支已存在时，用git switch lesson/16回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/16/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/16/test_profiler.py' test_profiler.py
cp '<本地HTML教程目录>/steps/16/.gitignore' .gitignore
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 在本机运行同一组测试 [终端]

```bash
cd '<本地02练习目录>'
'<本地HTML教程目录>/.venv/bin/python' -m unittest -v
```

预期：4个用例显示ok，末尾Ran 4 tests、OK。耗时会变化。

输出示意（以实际值替换占位符）：

```text
...
Ran 4 tests in <实际耗时>s
OK
```

不符合预期时：出现FAILED时查看用例名和预期／实际值；ModuleNotFoundError则先确认在同时包含两个Python文件的练习目录。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml test_profiler.py .gitignore
git commit -m "ci: lesson 16"
git push -u origin lesson/16
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/16。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/16。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/16?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

CI里同样显示Ran 4 tests与OK。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

测试通过是否来自新写的求和实现？

参考：不是，始终测试第12章的同一个total函数。
