import subprocess
import sys


def run_stage(mode, archive='dist/package.tar.gz'):
    commands = {
        'test': [[sys.executable, '-m', 'unittest', '-v']],
        'build': [
            ['mkdir', '-p', 'build'],
            ['c++', '-std=c++11', 'summary.cpp', '-o', 'build/native_sum'],
            ['./build/native_sum'],
            [sys.executable, 'package_artifact.py'],
        ],
        'smoke': [[sys.executable, 'smoke_artifact.py', archive]],
    }
    for command in commands[mode]:
        print('统一入口调用:', ' '.join(command), flush=True)
        subprocess.run(command, check=True)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'test'
    run_stage(mode, sys.argv[2] if len(sys.argv) > 2 else 'dist/package.tar.gz')
