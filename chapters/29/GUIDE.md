# 29 先把评论接收器放到main

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让默认分支具备issue_comment入口。

开始前：目前只有PR更新会触发Mini CI。

完成后：main中存在comment.yml；本章先不发compile评论。

## 先理解

GitHub评论事件读默认分支配置，必须先让接收器在那里。

### 评论与PR更新是不同事件

PR普通评论使用issue_comment，Issue评论也会产生这个事件。

### 本例只处理开放的同仓库PR

接收器核对PR、compile文字与协作者身份，然后查询编号和head；本章先发布这份配置。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/29
git branch --show-current
```

预期：最后一行应是lesson/29；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/29
```

不符合预期时：分支已存在时，用git switch lesson/29回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/29/.github/workflows/comment.yml' .github/workflows/comment.yml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/comment.yml
git commit -m "ci: lesson 29"
git push -u origin lesson/29
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/29。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/29。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/29?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

本章PR合入后，在GitHub main分支看到.github/workflows/comment.yml。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

为什么不能在接收器还没合入时验证新配置？

参考：issue_comment使用默认分支配置，分支上尚未合入的文件不会成为接收器。
