"""Offline regression tests. They never touch the real downloads, work folder or network."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import stat
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import compose
import restore as r


def row(name, body, group="project"):
    return dict(path=name, group=group, bytes=len(body), sha256=hashlib.sha256(body).hexdigest())


class Restoring(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.target = self.root / "destination"
        self.cache = self.root / "cache"
        self.cache.mkdir()
        quiet = contextlib.redirect_stdout(io.StringIO())
        quiet.__enter__()
        self.addCleanup(quiet.__exit__, None, None, None)

    def expand(self, entries, rows):
        file = self.cache / "01-HangDe-3D.zip"
        with zipfile.ZipFile(file, "w") as archive:
            for name, data in entries:
                archive.writestr(name, data)
        r.restore([dict(name=file.name, kind="zip", group="project")],
                  {i["path"]: i for i in rows}, self.cache, self.target)

    def test_utf8_repeat_and_modified_file(self):
        name = "校园/三维场景.blend"
        rows = [row(name, b"blend")]
        for _ in range(2):
            self.expand([(name, b"blend")], rows)
        file = self.target / name
        self.assertEqual(file.read_bytes(), b"blend")
        file.write_bytes(b"edits")
        with self.assertRaises(r.RestoreError):
            self.expand([(name, b"blend")], rows)
        self.assertEqual(file.read_bytes(), b"edits")

    def test_bad_archive_data_is_not_installed(self):
        with self.assertRaises(r.RestoreError):
            self.expand([("a", b"01")], [row("a", b"02")])
        self.assertFalse((self.target / "a").exists())

    def test_unlisted_payload(self):
        with self.assertRaises(r.RestoreError):
            self.expand([("extra.txt", b"a")], [])
        self.assertFalse((self.target / "extra.txt").exists())

    def test_no_cross_group(self):
        with self.assertRaises(r.RestoreError):
            self.expand([("a", b"1")], [row("a", b"1", "covers")])

    def test_unsafe_file_names(self):
        for n in ("", ".", "..", "../path", "x/../a", "/etc", "D:/video", "video:a",
                  "x//y", "CON", "nul.txt", "aux", "com1.mov", "x.", "x ", "a\\b", "a\0b"):
            with self.subTest(n=n), self.assertRaises(r.RestoreError):
                r.safe(self.target, n)

    def test_archive_links(self):
        item = zipfile.ZipInfo("link")
        item.create_system = 3
        item.external_attr = (stat.S_IFLNK | 0o777) << 16
        with self.assertRaises(r.RestoreError):
            self.expand([(item, b"target")], [row("link", b"target")])

    def test_no_replacement(self):
        tmp = self.root / "tmp"
        dest = self.root / "edited"
        tmp.write_bytes(b"new")
        dest.write_bytes(b"keep")
        with self.assertRaises((FileExistsError, r.RestoreError)):
            r.install(tmp, dest)
        self.assertEqual(dest.read_bytes(), b"keep")

    def test_numeric_join(self):
        rows = []
        for n, data in ((2, b"B"), (1, b"A"), (3, b"C")):
            path = self.cache / f"08-HangDe.mov.{n:03}"
            path.write_bytes(data)
            rows.append(dict(name=path.name, kind="part", group="prores", part=n, target="full.mov"))
        files = {"full.mov": row("full.mov", b"ABC", "prores")}
        with self.assertRaises(r.RestoreError):
            r.restore(rows[1:], files, self.cache, self.target)
        self.assertFalse((self.target / "full.mov").exists())
        r.restore(rows, files, self.cache, self.target)
        self.assertEqual((self.target / "full.mov").read_bytes(), b"ABC")

    def test_local_only(self):
        with patch.object(subprocess, "run") as command:
            with self.assertRaises(r.RestoreError):
                r.get_assets([dict(name="01-HangDe-3D.zip", bytes=9)], self.cache, False, "gh", r.TAG)
            command.assert_not_called()

    def test_select_tag_and_verify_before_copy(self):
        data = b"simulated"
        name = "12-HangDe-Shot01-0001-0055.zip"
        metadata = dict(row(name, data), name=name)

        def download(args, check):
            self.assertTrue(check)
            self.assertEqual(args[1:6], ["release", "download", r.FRAMES, "--repo", r.REPO])
            self.assertEqual(args[args.index("--pattern")+1], name)
            (Path(args[-1]) / name).write_bytes(data)

        with patch("shutil.which", return_value="gh"), patch("subprocess.run", side_effect=download) as command:
            for _ in range(2):
                r.get_assets([metadata], self.cache, True, "gh", r.FRAMES)
            self.assertEqual(command.call_count, 1)

    def test_manifest_groups_and_totals(self):
        for manifest, preset, tag, count in (("manifest.json", "all", r.TAG, None),
                                             ("frames.json", "frames", r.FRAMES, 925)):
            doc = json.loads((r.ROOT / manifest).read_text(encoding="utf-8"))
            self.assertEqual((doc["repo"], doc["tag"]), (r.REPO, tag))
            self.assertEqual({a["group"] for a in doc["assets"]}, set(r.PRESETS[preset]))
            if count is None:
                count = len(doc["files"])
                self.assertGreater(count, 250)
                self.assertEqual(len(doc["assets"]), 16)
                self.assertTrue(all(Path(f["path"]).suffix in (".csv", ".txt")
                                    for f in doc["files"] if f["group"] == "reference"))
            self.assertEqual(len(doc["files"]), count)
            self.assertEqual(len({f["path"].casefold() for f in doc["files"]}), count)
            self.assertEqual(len({a["name"] for a in doc["assets"]}), len(doc["assets"]))
            for file in doc["files"]:
                self.assertRegex(file["sha256"], r"^[a-f0-9]{64}$")
            for item in doc["assets"]:
                self.assertLess(item["bytes"], 2**31)
                self.assertRegex(item["sha256"], r"^[a-f0-9]{64}$")

    def test_frame_numbers(self):
        self.assertEqual(compose.span(None), (1, 925))
        self.assertEqual(compose.span(14), (653, 744))
        frames = json.loads((r.ROOT / "frames.json").read_text(encoding="utf-8"))
        for i in range(1, 18):
            start, end = compose.span(i)
            names = {x["path"] for x in frames["files"] if x["group"] == f"shot{i:02}"}
            self.assertEqual(names, {f"HD30-Real/raw/HD_{n:04}.png" for n in range(start, end+1)})

    def test_anonymous_download(self):
        payload = b"example-data"
        name = "02-HangDe-1080p.mp4"
        info = dict(row(name, payload), name=name)
        data = io.BytesIO(payload)
        data.geturl = lambda: "https://release-assets.githubusercontent.com/file"
        with patch("restore.urlopen", return_value=data) as remote:
            r.get_assets([info], self.cache, True, None, r.TAG)
            request = remote.call_args.args[0]
            self.assertFalse(request.has_header("Authorization"))
            self.assertEqual(request.full_url, f"https://github.com/{r.REPO}/releases/download/{r.TAG}/{name}")
        self.assertEqual((self.cache / name).read_bytes(), payload)

    @staticmethod
    def response(data, status=200, value=""):
        stream = io.BytesIO(data)
        stream.geturl = lambda: "https://release-assets.githubusercontent.com/file"
        stream.status = status
        stream.headers = {"Content-Range": value}
        return stream

    def test_reject_partial_receipt(self):
        name = "02-HangDe-1080p.mp4"
        info = dict(row(name, b"full"), name=name)
        data = [self.response(b"fu") for _ in range(3)]
        with patch("restore.urlopen", side_effect=data), self.assertRaises(r.RestoreError):
            r.get_assets([info], self.cache, True, None, r.TAG)
        self.assertFalse((self.cache / name).exists())

    def test_range_continues_download(self):
        name = "02-HangDe-1080p.mp4"
        info = dict(row(name, b"abcdef"), name=name)
        data = [self.response(b"abc"), self.response(b"def", 206, "bytes 3-5/6")]
        with patch("restore.urlopen", side_effect=data) as remote:
            r.get_assets([info], self.cache, True, None, r.TAG)
        self.assertEqual(remote.call_args.args[0].get_header("Range"), "bytes=3-")
        self.assertEqual((self.cache / name).read_bytes(), b"abcdef")

    def test_server_ignoring_range(self):
        name = "02-HangDe-1080p.mp4"
        info = dict(row(name, b"abcd"), name=name)
        with patch("restore.urlopen", side_effect=[self.response(b"ab"), self.response(b"abcd")]):
            r.get_assets([info], self.cache, True, None, r.TAG)
        self.assertEqual((self.cache / name).read_bytes(), b"abcd")

    def test_network_failure_then_success(self):
        name = "02-HangDe-1080p.mp4"
        info = dict(row(name, b"abc"), name=name)
        with patch("restore.urlopen", side_effect=[TimeoutError(), self.response(b"abc")]):
            r.get_assets([info], self.cache, True, None, r.TAG)
        self.assertEqual((self.cache / name).read_bytes(), b"abc")

    def test_reject_wrong_content_range(self):
        name = "02-HangDe-1080p.mp4"
        info = dict(row(name, b"abcd"), name=name)
        data = [self.response(b"ab"), self.response(b"cd", 206, "bytes 1-2/4")]
        with patch("restore.urlopen", side_effect=data), self.assertRaises(r.RestoreError):
            r.get_assets([info], self.cache, True, None, r.TAG)
        self.assertFalse((self.cache / name).exists())

    def test_wrong_host(self):
        name = "02-HangDe-1080p.mp4"
        info = dict(row(name, b"x"), name=name)
        data = io.BytesIO(b"x")
        data.geturl = lambda: "https://example.invalid/file"
        with patch("restore.urlopen", return_value=data), self.assertRaises(r.RestoreError):
            r.get_assets([info], self.cache, True, None, r.TAG)
        self.assertFalse((self.cache / name).exists())

    def test_only_frames_accept_shot(self):
        with self.assertRaises(r.RestoreError):
            r.main(["project", "--shot", "7", "--list"])


if __name__ == "__main__":
    unittest.main()
