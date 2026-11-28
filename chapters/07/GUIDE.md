# 07 提出第一个PR

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：创建从lesson/first-change到main的Pull Request。

开始前：GitHub上已有这个练习分支。

完成后：出现Open状态的PR，改动只有README这一行。

## 先理解

PR把候选修改展示出来，供合并前检查。

### base是要改进的主线

本例base选择main，表示希望把改动合进main。

### compare是携带修改的分支

compare选择lesson/first-change；合并方向是compare → base。

## 操作

### 1. 选择合并方向 [GitHub网页]

1. 仓库顶部点击Pull requests。
2. 点击New pull request。
3. base选main，compare选lesson/first-change。
4. 看下方diff，确认只增加README的一行。

页面：https://github.com/Orion-code22/msprof-ci-02/pulls

预期：比较页的方向是main ← lesson/first-change。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 2. 创建PR [GitHub网页]

1. 点击Create pull request。
2. Title填写“我的第一次README修改”。
3. 正文写“给README增加一行练习说明”。
4. 点击表单下方Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/first-change?expand=1

预期：进入一个Open状态的PR，记住它的编号。此时还没配置CI，没有Checks任务是正常的。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

PR为Open，Files changed中只有README的预期修改。

## 想一想

PR创建后，main已经包含修改了吗？

参考：还没有，需要下一章明确合并。
