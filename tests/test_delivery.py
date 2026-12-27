"""Check the public distribution index offline, without rendering or downloading media."""
import csv
import json
from pathlib import Path
import re
import unittest

from restore import ROOT, REPO, TAG, FRAMES


def table(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def read(name):
    return (ROOT / name).read_text(encoding="utf-8-sig")


class DeliveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.main = json.loads(read("manifest.json"))
        cls.frames = json.loads(read("frames.json"))

    def test_manifest_and_asset_digests(self):
        for index, tag, sums in ((self.main, TAG, "SHA256SUMS.txt"),
                                 (self.frames, FRAMES, "FRAMES-SHA256.txt")):
            self.assertEqual((index["repo"], index["tag"]), (REPO, tag))
            actual = read(sums).splitlines()
            expected = [item["sha256"] + "  " + item["name"] for item in index["assets"]]
            self.assertEqual(expected, actual)
            self.assertEqual(len(actual), len(set(actual)))

    def test_documented_download_targets(self):
        urls = set()
        for page in [ROOT / "README.md", *(ROOT / "docs").glob("*.md")]:
            urls.update(re.findall(r"\]\((https://github\.com/[^)\s]+/releases/download/[^)\s]+)\)",
                                   page.read_text(encoding="utf-8-sig")))
        expected = set()
        for index, sums in ((self.main, "SHA256SUMS.txt"), (self.frames, "FRAMES-SHA256.txt")):
            base = f"https://github.com/{REPO}/releases/download/{index['tag']}/"
            expected.add(base + sums)
            expected.update(base + item["name"] for item in index["assets"])
        self.assertEqual(urls, expected)

    def test_compiled_scenes_match_shot_table(self):
        records = table("guide/project/04_说明与参考/17镜头_三维场景核对.csv")
        names = {Path(f["path"]).name: f["sha256"] for f in self.main["files"]
                 if f["group"] == "project" and f["path"].endswith(".blend")}
        self.assertEqual(len(records), 17)
        self.assertEqual(len(names), 19)
        first = 1
        for i, (line, pack) in enumerate(zip(records, self.frames["assets"]), 1):
            self.assertEqual((int(line["序号"]), pack["shot"]), (i, i))
            self.assertEqual((int(line["入帧"]), pack["first"]), (first, first))
            self.assertEqual(int(line["出帧含"]), pack["last"])
            self.assertEqual(int(line["帧数"]), pack["last"] - first + 1)
            self.assertEqual(line["场景 SHA256"], names[line["源场景"]])
            self.assertEqual(int(line["缺失外部文件"]), 0)
            first = pack["last"] + 1
        self.assertEqual(first, 926)

    def test_prores_volume_plan(self):
        parts = [a for a in self.main["assets"] if a["kind"] == "part"]
        movie, = [f for f in self.main["files"] if f["group"] == "prores"]
        self.assertEqual([p["part"] for p in parts], list(range(1, 9)))
        self.assertTrue(all(p["target"] == movie["path"] for p in parts))
        self.assertEqual(sum(p["bytes"] for p in parts), movie["bytes"])

    def test_station_guide(self):
        info = table("guide/project/03_字幕与时间表/全线25站_字幕与出处.csv")
        single = read("guide/project/03_字幕与时间表/02_逐站单条_25站.srt")
        self.assertEqual(len(info), 25)
        self.assertEqual(single.count("-->"), 25)
        for i, row in enumerate(info, 1):
            self.assertEqual(int(row["导览顺序"]), i)
            self.assertIn(row["站名"], single)
            self.assertTrue(1 <= len(row["短介绍"]) <= 15)
            self.assertTrue(1 <= int(row["起始帧"]) <= int(row["结束帧含"]) <= 925)

    def test_reference_index_only(self):
        refs = [Path(f["path"]) for f in self.main["files"] if f["group"] == "reference"]
        self.assertEqual(sorted(f.suffix for f in refs), [".csv"] * 5 + [".txt"])
        self.assertEqual(len(table("guide/references/素材出处.csv")), 162)
        self.assertEqual(len(table("guide/references/网络视频与作者.csv")), 25)


if __name__ == "__main__":
    unittest.main()
