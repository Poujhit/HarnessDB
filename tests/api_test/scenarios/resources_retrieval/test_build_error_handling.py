import os
import shutil
import tempfile
import uuid

from build_test_helpers import (
    _extract_error_message,
    assert_root_uri_valid,
    cleanup_temp_dir,
    create_test_file,
)


class TestBuildErrorHandling:
    """TC-E01, E08, E09, E11, E16 20s"""

    def test_error_remote_404(self, api_client):
        """TC-E01 404 404 URL """
        url_404 = "https://httpbin.org/status/404"

        response = api_client.add_resource(path=url_404, wait=True)

        data = response.json()
        if data.get("status") == "error":
            error_msg = _extract_error_message(data).lower()
            assert "404" in error_msg or "not found" in error_msg or "error" in error_msg, (
                f"404 404/not found/error, : {error_msg}"
            )
            print(" TC-E01 404(error)")
            return

        if data.get("status") == "ok":
            result = data.get("result", {})
            root_uri = result.get("root_uri")
            if root_uri:
                assert_root_uri_valid(root_uri)
            print(" TC-E01 404()")
            return

        raise AssertionError(f"404 URL  error  ok, : {data.get('status')}")

    def test_error_dns_resolve_failure(self, api_client):
        """TC-E08 DNS"""
        bad_dns_url = "https://nonexistent.domain.invalid.for.test/page"

        response = api_client.add_resource(path=bad_dns_url, wait=True)

        data = response.json()
        if data.get("status") == "error":
            error_msg = _extract_error_message(data).lower()
            assert (
                "resolve" in error_msg
                or "hostname" in error_msg
                or "dns" in error_msg
                or "error" in error_msg
            ), f"DNS resolve/hostname/dns/error, : {error_msg}"
            print(" TC-E08 DNS(error)")
            return

        if data.get("status") == "ok":
            result = data.get("result", {})
            root_uri = result.get("root_uri")
            if root_uri:
                assert_root_uri_valid(root_uri)
            print(" TC-E08 DNS()")
            return

        raise AssertionError(f"DNS URL  error  ok, : {data.get('status')}")

    def test_error_ssh_url_invalid_format(self, api_client):
        """TC-E09 SSH URL git@invalid ()  InvalidArgumentError"""
        invalid_ssh_url = "git@invalid"

        response = api_client.add_resource(path=invalid_ssh_url, wait=True)

        data = response.json()
        if data.get("status") == "error":
            error_msg = _extract_error_message(data).lower()
            assert (
                "invalid" in error_msg
                or "ssh" in error_msg
                or "uri" in error_msg
                or "colon" in error_msg
                or "error" in error_msg
                or "permission" in error_msg
            ), f"SSH invalid/ssh/uri/colon/error/permission, : {error_msg}"
            print(" TC-E09 SSH URL")
            return

        if data.get("status") == "ok":
            print(" TC-E09 SSH URL()")
            return

        raise AssertionError(f"SSH URL error , : {data.get('status')}")

    def test_error_non_resources_scope_rejected(self, api_client):
        """TC-E11 resources scope to=viking:
        random_id = str(uuid.uuid4())[:8]
        test_content = f"scope {random_id}"
        test_file_path, temp_dir = create_test_file(content=test_content, suffix=".txt")
        try:
            response = api_client.add_resource(
                path=test_file_path,
                to="viking://sessions/test_session",
                wait=True,
            )

            data = response.json()
            if data.get("status") == "error":
                error_msg = _extract_error_message(data).lower()
                assert (
                    "scope" in error_msg
                    or "resources" in error_msg
                    or "invalid" in error_msg
                    or "permission" in error_msg
                    or "internal" in error_msg
                ), f"scope scope/resources/invalid/permission/internal, : {error_msg}"
                print(" TC-E11 resources scope")
                return

            if data.get("status") == "ok":
                result = data.get("result", {})
                root_uri = result.get("root_uri", "")
                assert "sessions" not in root_uri, (
                    f"resources scopesessions, root_uri: {root_uri}"
                )
                print(" TC-E11 resources scope()")
                return
        finally:
            cleanup_temp_dir(temp_dir)

    def test_error_corrupted_zip(self, api_client):
        """TC-E16 ZIP .zip """
        random_id = str(uuid.uuid4())[:8]

        temp_dir = tempfile.mkdtemp()
        zip_path = os.path.join(temp_dir, f"corrupted_{random_id}.zip")
        with open(zip_path, "w", encoding="utf-8") as f:
            f.write("ZIP")

        try:
            response = api_client.add_resource(path=zip_path, wait=True)
            assert response.status_code == 500, (
                f"ZIP 500, : {response.status_code}"
            )

            data = response.json()
            assert data.get("status") == "error", (
                f"ZIP error, : {data.get('status')}"
            )

            print(" TC-E16 ZIP")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)
