"""把 to_comb 文件夹里的所有 PDF 合并成一个 PDF。

支持两种运行方式：
1. 直接跑源码：python merge_pdf.py
2. 打包成 exe 后双击运行（使用者无需安装 Python）

依赖：pypdf
"""

from datetime import datetime
from pathlib import Path
import sys

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:  # 打包后不会触发；直接跑源码且未装依赖时会提示
    print("缺少 pypdf，请先运行：python -m pip install pypdf", file=sys.stderr)
    raise SystemExit(1)


def get_base_dir() -> Path:
    """返回程序所在目录。

    关键点：用 PyInstaller 打包成 exe 后，__file__ 指向系统的临时解压目录，
    而不是 exe 真正所在的位置。必须改用 sys.executable 的父目录，
    这样 to_comb 文件夹和结果文件才会出现在 exe 旁边。
    """
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def merge_pdfs(input_files, output_file) -> Path:
    output_path = Path(output_file).resolve()
    writer = PdfWriter()

    for filename in input_files:
        source = Path(filename).resolve()
        if source == output_path:
            raise ValueError(f"输出文件不能同时作为输入文件：{source}")
        if not source.is_file() or source.suffix.lower() != ".pdf":
            raise ValueError(f"找不到 PDF 文件：{source}")

        reader = PdfReader(str(source))
        if reader.is_encrypted:
            raise ValueError(f"无法合并加密 PDF：{source}")
        for page in reader.pages:
            writer.add_page(page)

    if not writer.pages:
        raise ValueError("输入文件中没有可合并的页面。")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("wb") as output:
        writer.write(output)
    return output_path


def pause() -> None:
    """双击运行时留住窗口，方便使用者看到结果，不然黑窗一闪就没了。"""
    try:
        input("\n按回车键退出……")
    except EOFError:
        pass


def main() -> int:
    base_dir = get_base_dir()
    input_dir = base_dir / "to_comb"

    # 文件夹不存在时自动创建，并告诉使用者下一步做什么
    if not input_dir.is_dir():
        input_dir.mkdir(parents=True, exist_ok=True)
        print(f"已创建文件夹：{input_dir}")
        print("请把要合并的 PDF 放进去，然后重新运行本程序。")
        return 0

    input_files = sorted(
        (path for path in input_dir.iterdir() if path.is_file() and path.suffix.lower() == ".pdf"),
        key=lambda path: path.name.lower(),
    )
    if not input_files:
        print(f"文件夹里还没有 PDF：{input_dir}")
        print("请把要合并的 PDF 放进去，然后重新运行本程序。")
        return 0

    print(f"准备合并 {len(input_files)} 个 PDF（按文件名排序）：")
    for path in input_files:
        print(f"  - {path.name}")

    output_file = base_dir / f"result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    try:
        output_path = merge_pdfs(input_files, output_file)
    except Exception as error:
        print(f"\n合并失败：{error}")
        return 1

    page_count = len(PdfReader(str(output_path)).pages)
    print(f"\n合并完成，共 {page_count} 页。")
    print(f"结果文件：{output_path}")
    return 0


if __name__ == "__main__":
    try:
        exit_code = main()
    except Exception as error:  # 兜底，避免双击时窗口直接消失看不到原因
        print(f"\n运行出错：{error}")
        exit_code = 1

    if getattr(sys, "frozen", False):
        pause()
    raise SystemExit(exit_code)
