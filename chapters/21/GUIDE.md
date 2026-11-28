# 21 构建一份Docker镜像

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：把已有测试环境保存成一个教学镜像。

开始前：本机Docker Desktop已经安装；已有4个UT。

完成后：docker image ls能看到mini-ci-learning。

## 先理解

这一章只完成镜像构建，下一章才启动容器。

### Dockerfile描述环境模板

FROM选基础环境，WORKDIR设置目录，COPY把项目文件放进去。

### CMD是以后启动时的默认命令

镜像构建时不会因为写了CMD就执行UT。build与run分开理解。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/21
git branch --show-current
```

预期：最后一行应是lesson/21；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/21
```

不符合预期时：分支已存在时，用git switch lesson/21回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
cp '<本地HTML教程目录>/steps/21/Dockerfile' Dockerfile
cp '<本地HTML教程目录>/steps/21/.dockerignore' .dockerignore
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 确认Docker后构建 [终端]

```bash
cd '<本地02练习目录>'
docker info
docker build -t mini-ci-learning .
docker image ls mini-ci-learning
```

预期：docker info有Server信息；构建成功后镜像列表有mini-ci-learning。

输出示意（以实际值替换占位符）：

```text
<构建与导出镜像日志>
REPOSITORY          TAG       ...
mini-ci-learning   latest    ...
```

不符合预期时：Cannot connect to the Docker daemon时先启动Docker Desktop，等待Server就绪；基础镜像下载失败属于网络问题，尚未运行UT。

### 4. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add Dockerfile .dockerignore
git commit -m "ci: lesson 21"
git push -u origin lesson/21
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/21。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 5. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/21。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/21?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

本机镜像列表出现mini-ci-learning。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

本章build成功，是否已经验证测试成功？

参考：还没有，CMD要等下一章docker run才执行。
