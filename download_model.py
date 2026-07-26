"""
下载 BAAI/bge-large-zh-v1.5 模型到当前目录
纯标准库实现，无需安装额外依赖
"""
import os
import json
import urllib.request
import urllib.error

MODEL_NAME = "BAAI/bge-large-zh-v1.5"
LOCAL_DIR = "/mnt/e/BGE-large-zh-v1.5"
BASE_URL = f"https://huggingface.co/{MODEL_NAME}/resolve/main"
API_URL = f"https://huggingface.co/api/models/{MODEL_NAME}"


def get_file_list():
    """从 HuggingFace API 获取模型文件列表"""
    print(f"正在获取模型文件列表: {API_URL}")
    req = urllib.request.Request(API_URL)
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode())
    files = []
    for sibling in data.get("siblings", []):
        if sibling.get("rfilename"):
            files.append(sibling["rfilename"])
    return files


def download_file(filename):
    """下载单个文件"""
    url = f"{BASE_URL}/{filename}"
    local_path = os.path.join(LOCAL_DIR, filename)
    os.makedirs(os.path.dirname(local_path), exist_ok=True)

    print(f"  下载: {filename} ...", end=" ", flush=True)
    try:
        urllib.request.urlretrieve(url, local_path)
        size_mb = os.path.getsize(local_path) / (1024 * 1024)
        print(f"完成 ({size_mb:.1f} MB)")
    except urllib.error.HTTPError as e:
        print(f"失败 (HTTP {e.code})")
    except Exception as e:
        print(f"失败 ({e})")


def main():
    print(f"模型: {MODEL_NAME}")
    print(f"目录: {LOCAL_DIR}")
    print("-" * 50)

    files = get_file_list()
    print(f"共 {len(files)} 个文件:\n")

    for f in files:
        print(f"  - {f}")
    print()

    for i, f in enumerate(files, 1):
        print(f"[{i}/{len(files)}]", end=" ")
        download_file(f)

    print("\n" + "=" * 50)
    print("下载完成!")
    print(f"文件保存在: {LOCAL_DIR}")

    # 最终文件列表
    print("\n本地文件:")
    total_size = 0
    for root, dirs, files_list in os.walk(LOCAL_DIR):
        for name in files_list:
            if name == os.path.basename(__file__):
                continue
            fpath = os.path.join(root, name)
            size_mb = os.path.getsize(fpath) / (1024 * 1024)
            rel_path = os.path.relpath(fpath, LOCAL_DIR)
            print(f"  {rel_path} ({size_mb:.1f} MB)")
            total_size += os.path.getsize(fpath)
    print(f"\n总大小: {total_size / (1024*1024):.1f} MB")


if __name__ == "__main__":
    main()
