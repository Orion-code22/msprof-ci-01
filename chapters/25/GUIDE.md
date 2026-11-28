# 25 让GitHub保存构建包

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：在Actions运行里看到上传的制品。

开始前：build会生成dist/package.tar.gz。

完成后：本次运行Summary的Artifacts区域出现mini-X64开头的制品。

## 先理解

Runner工作目录会结束，制品服务把本次输出保存下来。

### upload-artifact保存文件

path指向已有归档；if-no-files-found: error让缺失产物明确失败。

### 名字区分目标与运行

名称带Runner架构、run_id和run_attempt，后面按同名取得对应包。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/25
git branch --show-current
```

预期：最后一行应是lesson/25；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/25
```

不符合预期时：分支已存在时，用git switch lesson/25回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/25/.github/workflows/ci.yml' .github/workflows/ci.yml
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml
git commit -m "ci: lesson 25"
git push -u origin lesson/25
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/25。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/25。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/25?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 5. 在网页核对制品 [GitHub网页]

1. 打开本章PR对应的Mini CI。
2. 等build成功后回到本次运行Summary。
3. 找到Artifacts，核对mini-X64开头的名称及本次运行编号。

预期：看到本次上传记录即可。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

打开本次Actions Summary，Artifacts区域有对应制品。

本章验收后，按第8章已学的Merge pull request、Confirm merge合入；下一章再从更新后的main开始。

## 想一想

上传动作会替你编译或打包吗？

参考：不会，它只保存path匹配到的文件；前面构建必须真实成功。
