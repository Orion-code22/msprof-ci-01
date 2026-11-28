# 03 把仓库克隆到本机

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：在终端进入刚创建的本地仓库。

开始前：第2章的GitHub仓库已经存在。

完成后：本地msprof-ci-02目录有README.md和Git历史。

## 先理解

clone取得完整工作副本，后面修改都在这个目录中做。

### 云端与本地是两个位置

GitHub保存远端仓库，本机目录供你编辑。浏览器打开仓库不会自动生成本机目录。

### clone同时记住远端地址

Git通常把克隆来源命名为origin，后面用它推送和拉取。

## 操作

### 1. 确认HTTPS地址 [GitHub网页]

1. 在仓库主页点击绿色Code按钮。
2. 切到Local → HTTPS，地址应是https://github.com/Orion-code22/msprof-ci-02.git。

页面：https://github.com/Orion-code22/msprof-ci-02

预期：确认自己将克隆的账号和仓库名称。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 2. 在终端克隆并进入 [终端]

```bash
cd '<本地项目目录>'
git clone https://github.com/Orion-code22/msprof-ci-02.git
cd msprof-ci-02
pwd
ls
git status --short --branch
```

预期：clone显示克隆进度；pwd指向本地练习目录；ls有README.md；status显示main。

输出示意（以实际值替换占位符）：

```text
Cloning into 'msprof-ci-02'...
<克隆进度>
<本地02练习目录>
README.md
## main...origin/main
```

不符合预期时：目录已存在时先核对其中是否就是本仓库；是的话直接cd进入，不删除目录重新克隆。网络失败则先确认网页能打开本仓库。

## 只验收这一件事

pwd显示练习目录，git status显示main。

## 想一想

origin指哪一份仓库？

参考：指clone时取得代码的GitHub远端，不是本机目录名。
