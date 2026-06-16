@echo off
:: 切换到批处理文件自身所在目录（确保路径正确）
cd /d %~dp0

:: 检查并安装依赖
setlocal
echo 正在检查依赖...
bbs\Scripts\python.exe -m pip install -r requirements.txt
echo 依赖安装完成，开始运行签到脚本...

:: 用 start 命令启动新窗口：直接使用虚拟环境中的 python 运行 main.py，窗口保持打开
:: 如果你的虚拟环境不在 bbs，修改下面的路径到正确位置
start "" cmd /c "bbs\Scripts\python.exe main.py"