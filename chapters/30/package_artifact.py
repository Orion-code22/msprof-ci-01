import json
import os
import platform
import tarfile
from pathlib import Path

# 使用前面创建的 Python 文件与原生程序，不重新实现业务逻辑。
manifest = {
    'system': platform.system(),
    'arch': platform.machine(),
    'source_sha': os.environ.get('SOURCE_SHA', 'local-example'),
}
Path('build').mkdir(exist_ok=True)
Path('build/manifest.json').write_text(json.dumps(manifest))
Path('dist').mkdir(exist_ok=True)
with tarfile.open('dist/package.tar.gz', 'w:gz') as archive:
    for name in ['profiler.py', 'build/native_sum', 'build/manifest.json']:
        archive.add(name, arcname=Path(name).name)
print('已创建 dist/package.tar.gz')
print(manifest)
