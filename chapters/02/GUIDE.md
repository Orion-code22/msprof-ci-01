# 02 在GitHub创建仓库

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：亲手创建msprof-ci-02仓库。

开始前：浏览器已登录Orion-code22；不假设仓库已经存在。

完成后：GitHub上出现一个含README.md的main分支。

## 先理解

仓库先在网页上创建好，下一章再把它放到本机。

### 仓库是什么

它保存项目文件和提交历史。本章只建一个空起点，暂时不放workflow。

### main是什么

main是本课程的主分支。勾选README会产生起始文件与第一次提交。

## 操作

### 1. 打开创建仓库页面 [GitHub网页]

1. 确认右上角账号为Orion-code22。
2. 点击右上角“+” → New repository；也可以用本步骤的页面入口直接打开同一表单。

页面：https://github.com/new

预期：看到Create a new repository表单。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 2. 填写并创建 [GitHub网页]

1. Owner选择Orion-code22。
2. Repository name填msprof-ci-02。
3. Choose visibility选择Public。
4. 启用Add README；.gitignore与License暂时保持默认。
5. 点击Create repository。

预期：进入新仓库主页；分支框显示main，文件列表有README.md。

不符合预期时：提示仓库名已存在时，先打开现有仓库核对；不要反复点击创建。

## 只验收这一件事

地址是github.com/Orion-code22/msprof-ci-02，且能看到main和README.md。

## 想一想

这时本机是否已经有这个仓库？

参考：还没有。下一章的clone才会取得本机副本。
