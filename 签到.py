#!/usr/bin/env python3
"""
签到启动脚本
功能：
1. 检查并安装依赖
2. 运行签到主程序
"""
import os
import subprocess
import sys
import time

# 获取脚本所在目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# 虚拟环境中的 Python 解释器 (兼容 Windows Scripts 和 msys64 bin)
PYTHON_EXE = os.path.join(BASE_DIR, "bbs", "Scripts", "python.exe")
if not os.path.exists(PYTHON_EXE):
    PYTHON_EXE = os.path.join(BASE_DIR, "bbs", "bin", "python.exe")
# 依赖文件
REQUIREMENTS = os.path.join(BASE_DIR, "requirements.txt")
# 主程序
MAIN_PY = os.path.join(BASE_DIR, "main.py")


def check_dependencies() -> bool:
    """检查并安装依赖"""
    print("正在检查依赖...")
    if not os.path.exists(REQUIREMENTS):
        print(f"错误：找不到依赖文件 {REQUIREMENTS}")
        return False

    if not os.path.exists(PYTHON_EXE):
        print(f"错误：找不到虚拟环境 Python {PYTHON_EXE}")
        print("请先创建虚拟环境 bbs")
        return False

    # 使用虚拟环境中的 pip 安装依赖
    result = subprocess.run(
        [PYTHON_EXE, "-m", "pip", "install", "-r", REQUIREMENTS],
        cwd=BASE_DIR
    )

    if result.returncode != 0:
        print("依赖安装失败！")
        return False

    print("依赖检查完成")
    return True


def run_main() -> None:
    """运行签到主程序"""
    print("开始运行签到脚本...")
    if not os.path.exists(MAIN_PY):
        print(f"错误：找不到主程序 {MAIN_PY}")
        return

    # 直接运行主程序，不开新窗口
    subprocess.run([PYTHON_EXE, MAIN_PY], cwd=BASE_DIR)


def main() -> None:
    """主函数"""
    os.chdir(BASE_DIR)

    if not check_dependencies():
        return

    run_main()


if __name__ == "__main__":
    main()
