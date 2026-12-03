打包功能

需要安装 python.exe -m pip install --upgrade pip
    然后到程序所在目录，去py所在项目目录运行
    python -m PyInstaller --onefile --console --name MergePDF --collect-submodules pypdf merge_pdf.py
电脑已装 Python 3，且安装时勾选了 Add python.exe to PATH
    python --version
    pip --version
    安装 Python 3：官网下载，务必勾选 Add python.exe to PATH
    下载与安装步骤如下：

    打开 https://www.python.org/downloads/，点页面上的黄色按钮下载安装包（Windows installer，64 位）。
    双击安装包，‌第一屏最下方务必勾选 "Add python.exe to PATH"‌，再点 "Install Now"。
    装完后先把已打开的命令行窗口全部关掉（让环境变量生效），再重新打开做验证。
    验证是否装好：按 Win+R 输入 cmd 回车，依次敲下面两条命令，能各自打印出版本号就算成功。

-------

别人拿到 exe 后的使用流程
把 MergePDF.exe 放进任意空文件夹（建议桌面新建一个）。
双击运行一次，同目录自动生成 to_comb 文件夹。
把要合并的 PDF 全部复制进 to_comb。
再次双击 MergePDF.exe，同目录生成 result_年月日_时分秒.pdf，即为合并结果。
合并顺序按文件名排序，想让某个文件靠前就在名字前加 01_、02_ 前缀；反复使用只需替换 to_comb 里的文件，不会覆盖旧结果。完整说明（含参数、图标、常见问题处理）在这个文件里：