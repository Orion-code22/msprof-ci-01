# msprof CI · 01完整示例库

这是一套课程的完整示例仓库，包含全部36章。

- **01（本仓库）**：我验证的完整项目与逐章资料，供你对照。
- **02（msprof-ci-02）**：你按本地课件第2章亲手创建的练习仓库。之后所有章节始终在02中推进。

库名中的01、02区分示例与练习；章节不拆成多个仓库。

从 [全部章节](chapters/README.md) 进入；第1章只有 [YAML小例子](chapters/01/examples/structure.yml)。每章资料有一个目标、顺序操作与预期结果。操作以本地HTML课件为主，这里的说明和代码用于对照。

根目录是最终可运行的小项目，持续复用同一个total函数、UT、编译、打包与冒烟入口。GitHub仅执行根目录的.github/workflows；chapters里的快照作为资料保存。

<details><summary>查看最终项目的验证方式</summary>

```bash
python3 ci_entry.py test
python3 ci_entry.py build
python3 ci_entry.py smoke
```

预期依次看到4个UT的OK、原生结果20、归档创建和SMOKE PASS。需要Python与C++编译器。

CI会检查根目录教学程序，并在x86和ARM分别构建、上传制品和独立冒烟。chapters和sources是对照资料。

</details>

原msprof配置、工具包讲解源码及版本依据在sources中，保留其原许可证。本示例不执行正式msprof流水线或NPU系统测试。
