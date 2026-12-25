#!/usr/bin/env python3
"""把 Godot 工程处理成“压缩版”（和网页版同一套参数）。

做三件事：
  1. project.godot 打开 ETC2/ASTC 纹理压缩（Android/iOS 导出硬性要求）
  2. 所有贴图 .import 改成有损压缩 compress/mode=1 + compress/lossy_quality=Q（默认 0.5）
  3. 所有 .gltf.import 关掉切线、光照烘焙、LOD（纯贴图项目用不上，白占体积）

用法：
    python3 tools/lite.py <project_dir> [lossy_quality]
环境变量 LITE_Q 可代替第二个参数。
"""
import os
import re
import sys

# Windows 控制台默认 cp1252，打印中文会 UnicodeEncodeError
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def enable_etc2_astc():
    key = "textures/vram_compression/import_etc2_astc"
    with open("project.godot", encoding="utf-8") as f:
        g = f.read()
    if key in g:
        print("ETC2/ASTC: 已存在，跳过")
        return
    if "[rendering]" in g:
        g = g.replace("[rendering]", "[rendering]\n\n%s=true" % key, 1)
    else:
        g += "\n[rendering]\n\n%s=true\n" % key
    with open("project.godot", "w", encoding="utf-8") as f:
        f.write(g)
    print("ETC2/ASTC: 已开启")


def main():
    proj = sys.argv[1] if len(sys.argv) > 1 else "."
    q = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("LITE_Q", "0.5")
    os.chdir(proj)

    enable_etc2_astc()

    gltf_changed = tex_changed = 0
    for root, _, files in os.walk("."):
        for name in files:
            path = os.path.join(root, name)
            if name.endswith(".gltf.import"):
                with open(path, encoding="utf-8") as f:
                    s = f.read()
                old = s
                s = s.replace("meshes/ensure_tangents=true", "meshes/ensure_tangents=false")
                s = s.replace("meshes/light_baking=1", "meshes/light_baking=0")
                s = s.replace("meshes/generate_lods=true", "meshes/generate_lods=false")
                if s != old:
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(s)
                    gltf_changed += 1
            elif name.endswith(".import"):
                with open(path, encoding="utf-8") as f:
                    s = f.read()
                if "compress/mode=" not in s:
                    continue
                old = s
                s = re.sub(r"compress/mode=\d+", "compress/mode=1", s)
                if "compress/lossy_quality=" in s:
                    s = re.sub(r"compress/lossy_quality=[\d.]+", "compress/lossy_quality=%s" % q, s)
                else:
                    s = s.replace("compress/mode=1", "compress/mode=1\ncompress/lossy_quality=%s" % q, 1)
                if s != old:
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(s)
                    tex_changed += 1

    print("glTF 精简 %d 个，贴图有损 %d 个（lossy_quality=%s）" % (gltf_changed, tex_changed, q))


if __name__ == "__main__":
    main()
