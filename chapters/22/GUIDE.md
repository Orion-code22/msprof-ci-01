# 22 启动容器运行已有测试

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：在镜像启动的容器内跑同一组UT。

开始前：上一章镜像已经构建好。

完成后：容器日志显示Ran 4 tests与OK；CI的unit也使用同一基础镜像。

## 先理解

容器是由镜像启动的运行实例，不是另一个镜像文件。

### docker run才启动进程

默认CMD执行原unittest；--rm在退出后清理这个容器实例。

### Runner与容器各有职责

Runner是宿主执行资源，container.image是Job软件环境。这里直接使用镜像已有的Python，不再用setup-python安装另一份；宿主缓存的解释器可能依赖容器没有的系统库。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/22
git branch --show-current
```

预期：最后一行应是lesson/22；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/22
```

不符合预期时：分支已存在时，用git switch lesson/22回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/22/.github/workflows/ci.yml' .github/workflows/ci.yml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 在本机启动这个镜像 [终端]

```bash
cd '<本地02练习目录>'
docker run --rm mini-ci-learning
```

预期：容器实际运行4个用例，末尾为OK。

输出示意（以实际值替换占位符）：

```text
...
Ran 4 tests in <耗时>s
OK
```

不符合预期时：镜像不存在时先完成第21章；用例失败就读具体断言。修改源代码后要重新build，COPY才会带入新文件。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml
git commit -m "ci: lesson 22"
git push -u origin lesson/22
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/22。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/22。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/22?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

本机容器测试成功，CI unit任务也有容器准备与成功的UT日志。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

修改本地文件后，旧镜像内容会自动更新吗？

参考：不会；COPY发生在build时，要重新构建镜像。

<details><summary>AI生成的概念类比图</summary>

![概念类比](illustration.png)

</details>
