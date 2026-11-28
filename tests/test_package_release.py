import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

SPEC = importlib.util.spec_from_file_location(
    "package_release", Path(__file__).resolve().parents[1] / "tools/package_release.py"
)
release = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release)


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.output = self.root / "bin"
        self.destination = self.root / "dist"
        for name in release.RUNTIME_FILES:
            path = self.output / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"test fixture")
        (self.root / "ModInfo.xml").write_text('<xml><Version value="1.6.0.1" /></xml>')
        (self.root / "Version.txt").write_text("v1.6.0.1\n")
        asset = self.root / "Assets/ReachKillshotOverlayCanvas.unity3d"
        asset.parent.mkdir()
        asset.write_bytes(b"test fixture")
        for name in ("ModInfo.xml", "Version.txt", "Assets/ReachKillshotOverlayCanvas.unity3d"):
            (self.output / name).write_bytes((self.root / name).read_bytes())
        for name in release.DOC_FILES:
            (self.root / name).write_text("test documentation")

    def test_allowlist_and_checksum(self):
        (self.output / "Assembly-CSharp.dll").write_bytes(b"must not ship")
        archive, checksum = release.package(self.root, self.output, self.destination)
        with ZipFile(archive) as bundle:
            self.assertIsNone(bundle.testzip())
            self.assertEqual(
                set(bundle.namelist()),
                {f"DFKillshotPlink/{name}" for name in release.RUNTIME_FILES + release.DOC_FILES},
            )
        self.assertEqual(
            checksum.read_text(),
            f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n",
        )

    def test_missing_asset_fails(self):
        (self.output / release.RUNTIME_FILES[-1]).unlink()
        with self.assertRaises(FileNotFoundError):
            release.package(self.root, self.output, self.destination)
        self.assertFalse(self.destination.exists())

    def test_stale_metadata_fails(self):
        (self.output / "Version.txt").write_text("v0.0.0.0")
        with self.assertRaisesRegex(ValueError, "stale"):
            release.package(self.root, self.output, self.destination)

    def test_version_mismatch_fails(self):
        (self.root / "Version.txt").write_text("v0.0.0.0")
        with self.assertRaisesRegex(ValueError, "versions must match"):
            release.package(self.root, self.output, self.destination)


if __name__ == "__main__":
    unittest.main()
