import os
import shutil
import struct
import tempfile
import uuid
import wave

import pytest
from build_test_helpers import assert_root_uri_valid, assert_source_format


def _create_image_file(ext=".png"):
    try:
        from PIL import Image
    except ImportError:
        pytest.skip("Pillow ")

    random_id = str(uuid.uuid4())[:8]
    temp_dir = tempfile.mkdtemp()
    img_path = os.path.join(temp_dir, f"test_{random_id}{ext}")

    img = Image.new("RGB", (100, 100), color=(73, 109, 137))
    img.save(img_path)

    return img_path, temp_dir, random_id


def _create_audio_file(ext=".wav"):
    random_id = str(uuid.uuid4())[:8]
    temp_dir = tempfile.mkdtemp()
    audio_path = os.path.join(temp_dir, f"test_{random_id}{ext}")

    with wave.open(audio_path, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(44100)
        frames = b""
        for _i in range(44100):
            value = int(32767 * 0.5)
            frames += struct.pack("<h", value)
        wf.writeframes(frames)

    return audio_path, temp_dir, random_id


class TestBuildMediaResources:
    """TC-B13(PNG), B14(WAV) 20s"""

    def test_build_image_png(self, api_client):
        """TC-B13 (PNG) .png  /images/  source_format=image"""
        img_path, temp_dir, random_id = _create_image_file(".png")
        try:
            response = api_client.add_resource(path=img_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)
            assert "/images/" in root_uri, f" root_uri  /images/, : {root_uri}"

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, "image")

            print(f" TC-B13 (PNG), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_build_audio_wav(self, api_client):
        """TC-B14 (WAV) .wav  /audio/  source_format=audio"""
        audio_path, temp_dir, random_id = _create_audio_file(".wav")
        try:
            response = api_client.add_resource(path=audio_path, wait=True)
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
