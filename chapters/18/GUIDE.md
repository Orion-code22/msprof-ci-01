# 18 让文档改动跳过构建

> 这是本地HTML课件的对照稿。路径用占位符展示；在本机动手时，以HTML里已配置好的路径和命令为准。

![本章知识图](diagram.svg)

本章只完成：用一个README改动验证need_build=no。

开始前：unit和build有固定依赖。

完成后：文档PR里detect成功，unit与build按规则跳过。

## 先理解

把“需要做什么”与“真正执行了什么”分清楚。

### 先判断改动文件

changed_files.py比较base与本次测试版本；仅.md／.rst时输出no。

### 输出公开后才被if使用

Step写GITHUB_OUTPUT，Job outputs公开给下游；下游通过needs.detect.outputs.need_build决定执行。

## 操作

### 1. 从最新main建立本章分支 [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/18
git branch --show-current
```

预期：最后一行应是lesson/18；后续只在这个分支修改。

输出示意（以实际值替换占位符）：

```text
lesson/18
```

不符合预期时：分支已存在时，用git switch lesson/18回到它；有未提交改动时先保存自己的工作，不强制覆盖。

### 2. 把本章已有文件放进练习目录 [终端]

```bash
cd '<本地02练习目录>'
mkdir -p .github/workflows
cp '<本地HTML教程目录>/steps/18/.github/workflows/ci.yml' .github/workflows/ci.yml
cp '<本地HTML教程目录>/steps/18/changed_files.py' changed_files.py
```

预期：复制成功通常没有输出。只放入本章列出的文件，之前的文件继续保留。

不符合预期时：cp报找不到源文件时核对教程目录。提示符前的当前目录必须是你的练习仓库。

### 3. 保存并推送本章改动 [终端]

```bash
cd '<本地02练习目录>'
git diff --stat
git add .github/workflows/ci.yml changed_files.py
git commit -m "ci: lesson 18"
git push -u origin lesson/18
```

预期：diff应只包含本章文件；commit显示新提交，push后GitHub能看到lesson/18。

不符合预期时：出现nothing to commit时先核对文件是否复制到练习目录。push认证失败时先用gh auth status核对账号；不要继续提交别的改动。

### 4. 按第7章的方式提出本章PR [GitHub网页]

1. 确认base是main，compare是lesson/18。
2. 填写本章标题，点击Create pull request。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/18?expand=1

预期：看到一个Open状态的PR。本章只跟踪这一个PR。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 5. 先合入本章过滤配置 [GitHub网页]

1. 本章配置PR通过后，按第8章合入main。

预期：默认分支已经有detect与过滤规则。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

### 6. 只改README，提出文档PR [终端]

```bash
cd '<本地02练习目录>'
git switch main
git pull --ff-only
git switch -c lesson/docs-only
printf '\n文档跳过练习。\n' >> README.md
git add README.md
git commit -m "docs: try skip rule"
git push -u origin lesson/docs-only
```

预期：只提交README改动；推送后按第7章创建base为main的PR。

不符合预期时：先进入命令指定的目录，确认对应文件已在本地。

### 7. 核对文档PR后合入 [GitHub网页]

1. compare选择lesson/docs-only并创建PR。
2. 打开Mini CI：detect应success，unit和build应skipped。
3. 确认后按第8章合入这个文档PR。

页面：https://github.com/Orion-code22/msprof-ci-02/compare/main...lesson/docs-only?expand=1

预期：文档改动确实被规则跳过。

不符合预期时：先核对右上角账号是Orion-code22，以及地址中的仓库名是否正确。

## 只验收这一件事

先把本章配置PR合入，再做下方唯一的README验证：detect为no，其余skipped。

## 想一想

skipped能写成测试已通过吗？

参考：不能；它表示本次按规则没有执行。
