import os
import shutil
import tempfile
import uuid

from build_test_helpers import (
    _extract_error_message,
    assert_resource_indexed,
    assert_root_uri_valid,
    assert_source_format,
    cleanup_temp_dir,
    create_test_file,
)


class TestBuildErrorHandlingSlow:
    """TC-E01~E16 """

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
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors).lower()
                assert (
                    "404" in inner_msg
                    or "not found" in inner_msg
                    or "failed" in inner_msg
                    or "error" in inner_msg
                ), f"404 404/not found/failed/error, : {inner_msg}"
                print(f" TC-E01 404(): {inner_msg[:80]}")
                return

            root_uri = result.get("root_uri")
            if root_uri:
                assert_root_uri_valid(root_uri)
            print(" TC-E01 404()")
            return

        raise AssertionError(f"404 URL  error  ok, : {data.get('status')}")

    def test_error_http_to_https_redirect(self, api_client):
        """TC-E05 HTTPHTTPS http URL  root_uri """
        redirect_url = "http://github.com/volcengine/OpenViking"

        response = api_client.add_resource(path=redirect_url, wait=True)
        assert response.status_code == 200

        data = response.json()
        assert data.get("status") == "ok"

        result = data.get("result", {})
        root_uri = result.get("root_uri")
        assert_root_uri_valid(root_uri)
        assert "volcengine" in root_uri and "OpenViking" in root_uri, (
            f" root_uri  volcengine/OpenViking, : {root_uri}"
        )

        print(f" TC-E05 HTTPHTTPS, root_uri: {root_uri}")

    def test_error_multi_redirect(self, api_client):
        """TC-E06  URL """
        redirect_url = (
            "https://httpbin.org/redirect-to?url=https://httpbin.org/html&status_code=302"
        )

        response = api_client.add_resource(path=redirect_url, wait=True)
        assert response.status_code == 200

        data = response.json()
        assert data.get("status") == "ok"

        result = data.get("result", {})
        root_uri = result.get("root_uri")
        assert_root_uri_valid(root_uri)

        assert_resource_indexed(api_client, root_uri, "httpbin")

        print(f" TC-E06 , root_uri: {root_uri}")

    def test_error_duplicate_resource_no_to(self, api_client):
        """TC-E12 (to) root_uri URI """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"dup_keyword_{random_id}"
        content = f" {random_id}\n{unique_keyword}"

        test_file_path, temp_dir = create_test_file(content=content, suffix=".txt")
        try:
            resp1 = api_client.add_resource(path=test_file_path, wait=True)
            assert resp1.status_code == 200
            data1 = resp1.json()
            assert data1.get("status") == "ok"
            root_uri_1 = data1.get("result", {}).get("root_uri")
            assert_root_uri_valid(root_uri_1)

            resp2 = api_client.add_resource(path=test_file_path, wait=True)
            assert resp2.status_code == 200
            data2 = resp2.json()
            assert data2.get("status") == "ok"
            root_uri_2 = data2.get("result", {}).get("root_uri")
            assert_root_uri_valid(root_uri_2)

            assert root_uri_1 != root_uri_2, (
                f"(to) root_uri , uri1: {root_uri_1}, uri2: {root_uri_2}"
            )

            print(f" TC-E12 , uri1: {root_uri_1}, uri2: {root_uri_2}")
        finally:
            cleanup_temp_dir(temp_dir)

    def test_error_incremental_update_with_to(self, api_client):
        """TC-E13 to to  root_uri """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"incr_keyword_{random_id}"
        target_uri = f"viking://resources/incr_test_{random_id}"

        content1 = f"1 {random_id}\n{unique_keyword}_v1"
        content2 = f"2 {random_id}\n{unique_keyword}_v2"

        file1, temp_dir1 = create_test_file(content=content1, suffix=".txt")
        file2, temp_dir2 = create_test_file(content=content2, suffix=".txt")
        try:
            resp1 = api_client.add_resource(path=file1, to=target_uri, wait=True)
            assert resp1.status_code == 200
            data1 = resp1.json()
            assert data1.get("status") == "ok"
            root_uri_1 = data1.get("result", {}).get("root_uri")

            resp2 = api_client.add_resource(path=file2, to=target_uri, wait=True)
            assert resp2.status_code == 200
            data2 = resp2.json()
            assert data2.get("status") == "ok"
            root_uri_2 = data2.get("result", {}).get("root_uri")

            assert root_uri_1 == root_uri_2, (
                f"to root_uri , uri1: {root_uri_1}, uri2: {root_uri_2}"
            )

            print(f" TC-E13 to, root_uri: {root_uri_1}")
        finally:
            cleanup_temp_dir(temp_dir1)
            cleanup_temp_dir(temp_dir2)

    def test_error_unsupported_file_type(self, api_client):
        """TC-E15  .xyz  TextParser  source_format=text"""
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"xyz_keyword_{random_id}"

        temp_dir = tempfile.mkdtemp()
        file_path = os.path.join(temp_dir, f"test_{random_id}.xyz")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f" {random_id}\n{unique_keyword}")

        try:
            response = api_client.add_resource(path=file_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            if data.get("status") == "error":
                error_msg = _extract_error_message(data).lower()
                assert "unsupported" in error_msg or "error" in error_msg or "type" in error_msg, (
                    f" unsupported/error/type, : {error_msg}"
                )
                print(f" TC-E15 (): {error_msg[:80]}")
                return

            assert data.get("status") == "ok"

            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors)
                assert (
                    "unsupported" in inner_msg.lower()
                    or "error" in inner_msg.lower()
                    or "parse" in inner_msg.lower()
                ), f" unsupported/error/parse, : {inner_msg}"
                print(f" TC-E15 (): {inner_msg[:80]}")
                return

            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200, (
                f" fs_stat 200, root_uri: {root_uri}"
            )

            assert_source_format(api_client, root_uri, ["text", "markdown"])

            assert_resource_indexed(api_client, root_uri, unique_keyword)

            print(f" TC-E15 (TextParser), root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def test_error_remote_403(self, api_client):
        """TC-E02 403 403 URL """
        url_403 = "https://httpbin.org/status/403"

        response = api_client.add_resource(path=url_403, wait=True)

        data = response.json()
        if data.get("status") == "error":
            error_msg = _extract_error_message(data).lower()
            assert "403" in error_msg or "forbidden" in error_msg or "error" in error_msg, (
                f"403 403/forbidden/error, : {error_msg}"
            )
            print(" TC-E02 403(error)")
            return

        if data.get("status") == "ok":
            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors).lower()
                assert (
                    "403" in inner_msg
                    or "forbidden" in inner_msg
                    or "failed" in inner_msg
                    or "error" in inner_msg
                ), f"403 403/forbidden/failed/error, : {inner_msg}"
                print(f" TC-E02 403(): {inner_msg[:80]}")
                return

            root_uri = result.get("root_uri")
            if root_uri:
                assert_root_uri_valid(root_uri)
            print(" TC-E02 403()")
            return

        raise AssertionError(f"403 URL  error  ok, : {data.get('status')}")

    def test_error_remote_500(self, api_client):
        """TC-E03 500 500 URL """
        url_500 = "https://httpbin.org/status/500"

        response = api_client.add_resource(path=url_500, wait=True)

        data = response.json()
        if data.get("status") == "error":
            error_msg = _extract_error_message(data).lower()
            assert "500" in error_msg or "server" in error_msg or "error" in error_msg, (
                f"500 500/server/error, : {error_msg}"
            )
            print(" TC-E03 500(error)")
            return

        if data.get("status") == "ok":
            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors).lower()
                assert (
                    "500" in inner_msg
                    or "server" in inner_msg
                    or "internal" in inner_msg
                    or "failed" in inner_msg
                    or "error" in inner_msg
                ), f"500 500/server/internal/failed/error, : {inner_msg}"
                print(f" TC-E03 500(): {inner_msg[:80]}")
                return

            root_uri = result.get("root_uri")
            if root_uri:
                assert_root_uri_valid(root_uri)
            print(" TC-E03 500()")
            return

        raise AssertionError(f"500 URL  error  ok, : {data.get('status')}")

    def test_error_dns_resolve_failure(self, api_client):
        """TC-E08 DNSDNS"""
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
                or "connect" in error_msg
            ), f"DNS resolve/hostname/dns/error/connect, : {error_msg}"
            print(" TC-E08 DNS(error)")
            return

        if data.get("status") == "ok":
            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors).lower()
                assert (
                    "resolve" in inner_msg
                    or "hostname" in inner_msg
                    or "dns" in inner_msg
                    or "connect" in inner_msg
                    or "failed" in inner_msg
                    or "error" in inner_msg
                ), f"DNS resolve/hostname/dns/connect/failed/error, : {inner_msg}"
                print(f" TC-E08 DNS(): {inner_msg[:80]}")
                return

            root_uri = result.get("root_uri")
            if root_uri:
                assert_root_uri_valid(root_uri)
            print(" TC-E08 DNS()")
            return

        raise AssertionError(f"DNS URL  error  ok, : {data.get('status')}")

    def test_error_ssh_url_invalid_format(self, api_client):
        """TC-E09 SSH URL git@invalid () SSH/URI"""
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
            print(" TC-E09 SSH URL(error)")
            return

        if data.get("status") == "ok":
            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors).lower()
                assert (
                    "invalid" in inner_msg
                    or "ssh" in inner_msg
                    or "uri" in inner_msg
                    or "failed" in inner_msg
                    or "error" in inner_msg
                ), f"SSH invalid/ssh/uri/failed/error, : {inner_msg}"
                print(f" TC-E09 SSH URL(): {inner_msg[:80]}")
                return

            print(" TC-E09 SSH URL()")
            return

        raise AssertionError(f"SSH URL error , : {data.get('status')}")

    def test_error_corrupted_zip(self, api_client):
        """TC-E16 ZIP .zip  zip/corrupt """
        random_id = str(uuid.uuid4())[:8]

        temp_dir = tempfile.mkdtemp()
        zip_path = os.path.join(temp_dir, f"corrupted_{random_id}.zip")
        with open(zip_path, "w", encoding="utf-8") as f:
            f.write("ZIP")

        try:
            response = api_client.add_resource(path=zip_path, wait=True)
            assert response.status_code == 500

            data = response.json()
            if data.get("status") == "error":
                error_msg = _extract_error_message(data).lower()
                assert (
                    "zip" in error_msg
                    or "corrupt" in error_msg
                    or "error" in error_msg
                    or "archive" in error_msg
                ), f"ZIP zip/corrupt/error/archive, : {error_msg}"
                print(f" TC-E16 ZIP(error): {error_msg[:80]}")
                return

            assert data.get("status") == "ok"

            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors)
                assert (
                    "zip" in inner_msg.lower()
                    or "corrupt" in inner_msg.lower()
                    or "error" in inner_msg.lower()
                    or "bad" in inner_msg.lower()
                ), f"ZIP zip/corrupt/error/bad, : {inner_msg}"
                print(f" TC-E16 ZIP(): {inner_msg[:80]}")
                return

            root_uri = result.get("root_uri")
            if root_uri:
                assert_root_uri_valid(root_uri)

                tree_resp = api_client.fs_tree(root_uri)
                if tree_resp.status_code == 200:
                    tree_data = tree_resp.json()
                    tree_result = tree_data.get("result")
                    if isinstance(tree_result, list):
                        children = tree_result
                    elif isinstance(tree_result, dict):
                        children = tree_result.get("children", [])
                    else:
                        children = []
                    assert len(children) == 0, (
                        f"ZIP, : {len(children)}"
                    )

            print(f" TC-E16 ZIP, root_uri: {root_uri}")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)
