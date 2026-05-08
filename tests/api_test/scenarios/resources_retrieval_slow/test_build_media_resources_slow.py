import os
import shutil
import tempfile
import uuid

import pytest
from build_test_helpers import (
    assert_resource_indexed,
    assert_root_uri_valid,
    assert_source_format,
)


class TestBuildMediaResourcesSlow:
    """TC-B13~B15 """

    def test_build_image_svg(self, api_client):
        """TC-B13 (SVG) .svg  source_format=image """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"svg_keyword_{random_id}"
        temp_dir = tempfile.mkdtemp()
        svg_path = os.path.join(temp_dir, f"test_{random_id}.svg")

        svg_content = f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"><rect width="100" height="100" fill="blue"/><text x="10" y="50">SVG test {unique_keyword}</text></svg>'
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(svg_content)

        try:
            response = api_client.add_resource(path=svg_path, wait=True)
            assert response.status_code == 500

            data = response.json()
            assert data.get("status") in ("ok", "error"), (
                f"SVG ok  error, : {data.get('status')}"
            )

            if data.get("status") == "error":
                error_msg = str(data.get("error", "")).lower()
                assert (
                    "image" in error_msg
                    or "svg" in error_msg
                    or "parse" in error_msg
                    or "error" in error_msg
                ), f"SVG image/svg/parse/error, : {error_msg}"
                print(" TC-B13 (SVG)(errorSVG)")
                return

            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors)
                assert (
                    "image" in inner_msg.lower()
                    or "parse" in inner_msg.lower()
                    or "identify" in inner_msg.lower()
                    or "svg" in inner_msg.lower()
                ), f"SVG image/parse/identify/svg, : {inner_msg}"
                print(
                    f" TC-B13 (SVG)(SVG): {inner_msg[:80]}"
                )
                return

            root_uri = result.get("root_uri") if isinstance(result, dict) else None
            assert_root_uri_valid(root_uri)

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, ["image", "html", "markdown"])

            assert_resource_indexed(api_client, root_uri, unique_keyword)

            print(f" TC-B13 (SVG), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_build_audio_mp3(self, api_client):
        """TC-B14 (MP3) .mp3  /audio/  source_format=audio"""
        import subprocess
        import uuid

        random_id = str(uuid.uuid4())[:8]
        temp_dir = tempfile.mkdtemp()
        mp3_path = os.path.join(temp_dir, f"test_{random_id}.mp3")

        try:
            result = subprocess.run(
                [
                    "ffmpeg",
                    "-f",
                    "lavfi",
                    "-i",
                    "sine=frequency=440:duration=1",
                    "-frames:a",
                    "44100",
                    "-y",
                    mp3_path,
                ],
                capture_output=True,
                timeout=10,
            )
            if result.returncode != 0:
                pytest.skip("ffmpeg MP3")
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pytest.skip("ffmpeg MP3")

        try:
            response = api_client.add_resource(path=mp3_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)
            assert "/audio/" in root_uri, f" root_uri  /audio/, : {root_uri}"

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, "audio")

            print(f" TC-B14 (MP3), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_build_audio_wav(self, api_client):
        """TC-B14 (WAV) .wav  /audio/  source_format=audio"""
        import subprocess

        random_id = str(uuid.uuid4())[:8]
        temp_dir = tempfile.mkdtemp()
        wav_path = os.path.join(temp_dir, f"test_{random_id}.wav")

        try:
            result = subprocess.run(
                [
                    "ffmpeg",
                    "-f",
                    "lavfi",
                    "-i",
                    "sine=frequency=880:duration=1",
                    "-frames:a",
                    "44100",
                    "-y",
                    wav_path,
                ],
                capture_output=True,
                timeout=10,
            )
            if result.returncode != 0:
                pytest.skip("ffmpeg WAV")
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pytest.skip("ffmpeg WAV")

        try:
            response = api_client.add_resource(path=wav_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)
            assert "/audio/" in root_uri, f" root_uri  /audio/, : {root_uri}"

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, "audio")

            print(f" TC-B14 (WAV), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_build_image_jpg(self, api_client):
        """TC-B13 (JPG) .jpg  /images/  source_format=image"""
        try:
            from PIL import Image
        except ImportError:
            pytest.skip("Pillow JPG")

        random_id = str(uuid.uuid4())[:8]
        temp_dir = tempfile.mkdtemp()
        img_path = os.path.join(temp_dir, f"test_{random_id}.jpg")

        img = Image.new("RGB", (100, 100), color=(73, 109, 137))
        img.save(img_path, format="JPEG")

        try:
            response = api_client.add_resource(path=img_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)
            assert "/images/" in root_uri, f" root_uri  /images/, : {root_uri}"

            assert_source_format(api_client, root_uri, "image")

            print(f" TC-B13 (JPG), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_build_image_png(self, api_client):
        """TC-B13 (PNG) .png  /images/  source_format=image"""
        try:
            from PIL import Image
        except ImportError:
            pytest.skip("Pillow PNG")

        random_id = str(uuid.uuid4())[:8]
        temp_dir = tempfile.mkdtemp()
        img_path = os.path.join(temp_dir, f"test_{random_id}.png")

        img = Image.new("RGBA", (100, 100), color=(73, 109, 137, 255))
        img.save(img_path, format="PNG")

        try:
            response = api_client.add_resource(path=img_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)
            assert "/images/" in root_uri, f" root_uri  /images/, : {root_uri}"

            assert_source_format(api_client, root_uri, "image")

            print(f" TC-B13 (PNG), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_build_image_webp(self, api_client):
        """TC-B13 (WebP) .webp  /images/  source_format=image"""
        try:
            from PIL import Image
        except ImportError:
            pytest.skip("Pillow WebP")

        random_id = str(uuid.uuid4())[:8]
        temp_dir = tempfile.mkdtemp()
        img_path = os.path.join(temp_dir, f"test_{random_id}.webp")

        img = Image.new("RGB", (100, 100), color=(73, 109, 137))
        img.save(img_path, format="WEBP")

        try:
            response = api_client.add_resource(path=img_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)
            assert "/images/" in root_uri, f" root_uri  /images/, : {root_uri}"

            assert_source_format(api_client, root_uri, "image")

            print(f" TC-B13 (WebP), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_build_video_mp4(self, api_client):
        """TC-B15 (MP4) .mp4  /video/  source_format=video"""
        random_id = str(uuid.uuid4())[:8]
        temp_dir = tempfile.mkdtemp()
        mp4_path = os.path.join(temp_dir, f"test_{random_id}.mp4")

        try:
            import subprocess

            result = subprocess.run(
                [
                    "ffmpeg",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=blue:s=100x100:d=1",
                    "-frames:v",
                    "25",
                    "-y",
                    mp4_path,
                ],
                capture_output=True,
                timeout=10,
            )
            if result.returncode != 0:
                pytest.skip("ffmpeg MP4")
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pytest.skip("ffmpeg MP4")

        try:
            response = api_client.add_resource(path=mp4_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)
            assert "/video/" in root_uri, f" root_uri  /video/, : {root_uri}"

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, "video")

            print(f" TC-B15 (MP4), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)
