# 32 用统一入口调用已有动作

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让test、build、smoke通过ci_entry.py路由到原命令。

开始前：几个动作的命令已经分别跑通。

完成后：统一入口继续完成原测试、构建、打包与冒烟。

## 先理解

原msprof会调用外部CI工具入口；先在小项目里理解一层路由。

### 入口不复制业务

test调用unittest，build调用已有编译与打包，smoke调用已有验证文件。

### 下层失败继续向上报告

subprocess.run(..., check=True)让子进程非零时抛错，入口不能吞掉失败。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/32
git branch --show-current
```

预期：最后一行应是lesson/32；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/32
```

不符合预期时：分支已存在时，用git switch lesson/32回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/32/.github/workflows/ci.yml' .github/workflows/ci.yml
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/32/.github/workflows/build.yml' .github/workflows/build.yml
cp '<本地HTML教程目录>/steps/32/ci_entry.py' ci_entry.py
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 通过同一入口调用已有动作 [终端]

```bash
cd '<本地02练习目录>'
'<本地HTML教程目录>/.venv/bin/python' ci_entry.py test
'<本地HTML教程目录>/.venv/bin/python' ci_entry.py build
'<本地HTML教程目录>/.venv/bin/python' ci_entry.py smoke
```

预期：依次见UT的OK、原生输出20与归档路径，最后SMOKE PASS。

输出示意（以实际值替换占位符）：

```text
... OK
... 20
已创建 dist/package.tar.gz
SMOKE PASS: <manifest>
```

不符合预期时：先判断失败在test、编译、打包还是smoke，回到对应章节处理，不重写入口来跳过失败。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml .github/workflows/build.yml ci_entry.py
git commit -m "ci: lesson 32"
git push -u origin lesson/32
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/32。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/32。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/32?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

CI与本地都通过统一入口，底层仍是前面已有文件。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

workflow调用一行入口后，能停在这里不追实现吗？

参考：不能，要继续看入口最后调用了哪些实际命令。
