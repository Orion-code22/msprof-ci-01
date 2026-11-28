# 06 把分支推送到GitHub

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：让GitHub也出现lesson/first-change分支。

开始前：本地分支已有第5章提交。

完成后：在GitHub分支菜单能选到lesson/first-change。

## 先理解

push上传本地提交；上传不会自动合并main，也不会自动创建PR。

### push指定源分支

origin是远端名称，lesson/first-change是要上传的本地分支。

### -u记录跟踪关系

第一次推送加-u；同一分支以后的修复通常只需git push。

## 操作

### 1. 推送当前练习分支 [终端]

```bash
cd '<本地02练习目录>'
git push -u origin lesson/first-change
git branch -vv
```

预期：显示分支推送成功，并出现origin/lesson/first-change的跟踪信息。

输出示意（以实际值替换占位符）：

```text
<推送进度>
branch 'lesson/first-change' set up to track 'origin/lesson/first-change'.
```

不符合预期时：认证失败时先执行gh auth status核对本机登录账号；本机已经配置过GitHub CLI，可用gh auth setup-git --hostname github.com连接Git认证后重试push。

### 2. 在网页查看刚推送的分支 [GitHub网页]

1. 打开仓库Code页。
2. 点击当前显示main的分支下拉框。
3. 搜索并选择lesson/first-change，打开README.md。

页面：https://github.com/Orion-code22/msprof-ci-02

预期：能看到第5章新增的一行；此时main还没有这一行。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

网页上的lesson/first-change包含你的提交。

## 想一想

push是否等于把修改合入main？

参考：不等于。它只上传这个分支；PR与合并分别在下一章学习。
