"""
合并 pytorch_model.bin 的分片文件，恢复完整模型。
Clone 后运行: python3 merge_model.py
"""
import os
import glob

LOCAL_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(LOCAL_DIR, "pytorch_model.bin")


def main():
    parts = sorted(glob.glob(os.path.join(LOCAL_DIR, "pytorch_model.bin.part*")))
    if not parts:
        print("错误: 未找到分片文件 pytorch_model.bin.part*")
        print("提示: 请确认分片文件与脚本在同一目录")
        return

    if os.path.exists(TARGET):
        expected = sum(os.path.getsize(p) for p in parts)
        actual = os.path.getsize(TARGET)
        if actual == expected:
            print(f"已存在完整文件: {TARGET} ({actual / (1024**2):.0f} MB)，跳过合并")
            return
        else:
            print(f"已有不完整文件，将覆盖重写")

    print(f"合并 {len(parts)} 个分片 -> pytorch_model.bin ...")
    total = 0
    with open(TARGET, "wb") as out:
        for p in parts:
            with open(p, "rb") as f:
                data = f.read()
                out.write(data)
                total += len(data)
    print(f"完成. 总大小: {total / (1024**2):.0f} MB")

    # 验证
    expected = sum(os.path.getsize(p) for p in parts)
    if total == expected:
        print("验证通过，文件完整")
    else:
        print(f"警告: 大小不匹配 {total} != {expected}")


if __name__ == "__main__":
    main()
