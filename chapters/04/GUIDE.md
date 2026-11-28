# 04 创建并查看分支

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：建立lesson/first-change，并确认当前就在它上面。

开始前：本机已有main分支。

完成后：当前分支变成lesson/first-change，main仍保留。

## 先理解

分支让你先独立修改，再通过PR把修改合回main。

### 创建与切换同时完成

git switch -c NAME会创建分支并切换过去。

### 星号表示当前分支

git branch列出本地分支；星号*所在行就是当前分支。这个分支还没有推到GitHub。

## 操作

### 1. 创建分支并核对 [终端]

```bash
cd '<本地02练习目录>'
git switch -c lesson/first-change
git branch
git branch --show-current
```

预期：列表有main与lesson/first-change；星号在lesson/first-change，最后一行也是该名称。

输出示意（以实际值替换占位符）：

```text
* lesson/first-change
  main
lesson/first-change
```

不符合预期时：提示分支已存在时，改用git switch lesson/first-change回到它，再运行查看命令。

## 只验收这一件事

git branch --show-current输出lesson/first-change。

## 想一想

只创建本地分支后，GitHub会马上出现它吗？

参考：不会，还要到第6章push。
