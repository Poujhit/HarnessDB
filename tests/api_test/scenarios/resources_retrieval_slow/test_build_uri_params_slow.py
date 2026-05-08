import uuid

from build_test_helpers import (
    _extract_error_message,
    assert_root_uri_valid,
    cleanup_temp_dir,
    create_test_file,
)


class TestBuildUriParamsSlow:
    """TC-E11, E17, E18 URI"""

    def test_build_with_to_param(self, api_client):
        """TC-E17 to root_uri == to"""
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"to_keyword_{random_id}"
        target_uri = f"viking://resources/to_test_{random_id}"

        content = f"to {random_id}\n{unique_keyword}"
        test_file_path, temp_dir = create_test_file(content=content, suffix=".txt")
        try:
            response = api_client.add_resource(path=test_file_path, to=target_uri, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert root_uri == target_uri, (
                f"to root_uri  to, : {target_uri}, : {root_uri}"
            )

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            print(f" TC-E17 to, root_uri: {root_uri}")
        finally:
            cleanup_temp_dir(temp_dir)

    def test_build_with_parent_param(self, api_client):
        """TC-E18 parent root_uri  parent """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"parent_keyword_{random_id}"
        parent_uri = f"viking://resources/parent_test_{random_id}"

        mkdir_resp = api_client.fs_mkdir(parent_uri)
        assert mkdir_resp.status_code == 200, (
            f"parent, fs_mkdir: {mkdir_resp.status_code}, body: {mkdir_resp.text}"
        )

        content = f"parent {random_id}\n{unique_keyword}"
        test_file_path, temp_dir = create_test_file(content=content, suffix=".txt")
        try:
            response = api_client.add_resource(path=test_file_path, parent=parent_uri, wait=True)
            assert response.status_code == 200

            data = response.json()
            if data.get("status") == "error":
                error_msg = _extract_error_message(data)
                raise AssertionError(f"parent, parent: {error_msg}")

            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors)
                raise AssertionError(f"parent(): {inner_msg}")

            root_uri = result.get("root_uri") if isinstance(result, dict) else None
            assert_root_uri_valid(root_uri)
            assert root_uri.startswith(parent_uri), (
                f"parent root_uri  parent , parent: {parent_uri}, : {root_uri}"
            )

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            print(f" TC-E18 parent, root_uri: {root_uri}")
        finally:
            cleanup_temp_dir(temp_dir)

    def test_build_non_resources_scope_rejected(self, api_client):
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
