# 09 同步本机main

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：把已经合并的远端main拉回本机。

开始前：网页main已更新，本机还在练习分支。

完成后：本机切回main并包含新增文字。

## 先理解

远端合并不替你更新本地副本；下一次练习要从新main出发。

### switch负责切换位置

git switch main让工作区回到本地main。

### pull负责同步远端

git pull --ff-only拉取并快进到远端main。最后再用status与README核对。

## 操作

### 1. 切回并同步main [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git branch --show-current
tail -n 3 README.md
git status --short
```

预期：显示更新摘要或Already up to date.；当前分支为main，README包含新增文字；最后status为空。

输出示意（以实际值替换占位符）：

```text
<更新摘要>
main
...
我的第一次CI练习。
<最后status无输出>
```

不符合预期时：提示本地改动会被覆盖时先用git status检查并保存自己的工作；--ff-only失败时先停下来核对历史，不使用强制命令。

## 只验收这一件事

当前是main，README已同步，工作区干净。

## 想一想

下一次新分支应该从哪里建立？

参考：从刚更新后的main建立，带上已经合入的修改。
