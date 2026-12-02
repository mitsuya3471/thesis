"""学生に配る論文キット（ZIP）を作る。

使い方:
    python scripts/build_kit.py 出力先.zip

skills フォルダのスキルと決まり、変換スクリプト、卒業論文テンプレートを、
学生のリポジトリの直下で展開すればそのまま使える並びにまとめる。

    .github/skills/ronbun-*/SKILL.md
    .github/instructions/ronbun.instructions.md
    論文/材料/.gitkeep
    論文/変換/md2docx.py
    論文/変換/卒業論文テンプレート.dotx

ファイル名に日本語を含むので、Windows の Expand-Archive で文字化けしないよう、
Python の zipfile で作る（日本語の名前には UTF-8 の印が付く）。
"""
import sys
import zipfile
from pathlib import Path

ルート = Path(__file__).resolve().parent.parent


def 作る(出力先):
    中身 = []
    for skill in sorted((ルート / "skills").glob("ronbun-*/SKILL.md")):
        中身.append((skill, f".github/skills/{skill.parent.name}/SKILL.md"))
    中身.append((ルート / "skills/ronbun.instructions.md", ".github/instructions/ronbun.instructions.md"))
    中身.append((ルート / "scripts/md2docx.py", "論文/変換/md2docx.py"))
    中身.append((ルート / "forms/卒業論文テンプレート.dotx", "論文/変換/卒業論文テンプレート.dotx"))

    Path(出力先).parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(出力先, "w", zipfile.ZIP_DEFLATED) as z:
        for 元, 名前 in 中身:
            z.write(元, 名前)
        z.writestr("論文/材料/.gitkeep", "")
    for _, 名前 in 中身:
        print(名前)
    print("論文/材料/.gitkeep")
    print("作成しました:", 出力先)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    作る(sys.argv[1])
