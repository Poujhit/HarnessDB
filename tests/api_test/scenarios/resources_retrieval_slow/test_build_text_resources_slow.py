import uuid

from build_test_helpers import (
    assert_resource_indexed,
    assert_root_uri_valid,
    assert_source_format,
    cleanup_temp_dir,
    create_test_file,
)


class TestBuildTextResourcesSlow:
    """TC-B01, B02, B14, B15 """

    def test_build_txt_file(self, api_client):
        """TC-B01  .txt  source_format=text """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"txt_keyword_{random_id}"
        content = f" {random_id}\n{unique_keyword}\ntxt"

        test_file_path, temp_dir = create_test_file(content=content, suffix=".txt")
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, ["text", "markdown"])

            assert_resource_indexed(api_client, root_uri, unique_keyword)

            print(f" TC-B01 , root_uri: {root_uri}")
        finally:
            cleanup_temp_dir(temp_dir)

    def test_build_markdown_file(self, api_client):
        """TC-B02 Markdown .md  heading """
        from build_test_helpers import assert_tree_has_child_nodes

        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"md_keyword_{random_id}"
        content = (
            f"
            f"{unique_keyword}\n\n"
            f"
            f"
            f"
        )

        test_file_path, temp_dir = create_test_file(content=content, suffix=".md")
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, "markdown")

            assert_tree_has_child_nodes(api_client, root_uri, min_nodes=1)

            assert_resource_indexed(api_client, root_uri, unique_keyword)

            print(f" TC-B02 Markdown, root_uri: {root_uri}")
        finally:
            cleanup_temp_dir(temp_dir)

    def test_build_empty_file(self, api_client):
        """TC-B15  .txt  root_uri fs_stat source_format """
        from build_test_helpers import assert_source_format

        test_file_path, temp_dir = create_test_file(content="", suffix=".txt")
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            if data.get("status") == "error":
                error_msg = str(data.get("error", ""))
                assert "empty" in error_msg.lower() or "error" in error_msg.lower(), (
                    f" empty/error, : {error_msg}"
                )
                print(f" TC-B15 (): {error_msg[:80]}")
                return

            assert data.get("status") == "ok"

            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors)
                assert (
                    "empty" in inner_msg.lower()
                    or "error" in inner_msg.lower()
                    or "parse" in inner_msg.lower()
                ), f" empty/error/parse, : {inner_msg}"
                print(f" TC-B15 (): {inner_msg[:80]}")
                return

            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200, f" fs_stat 200, root_uri: {root_uri}"

            assert_source_format(api_client, root_uri, ["text", "markdown", ""])

            print(f" TC-B15 , root_uri: {root_uri}")
        finally:
            cleanup_temp_dir(temp_dir)

    def test_build_raw_content(self, api_client):
        """TC-B14 """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"raw_keyword_{random_id}"
        raw_content = (
            f" {random_id}\n{unique_keyword}\n"
        )

        test_file_path, temp_dir = create_test_file(content=raw_content, suffix=".txt")
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200

            data = response.json()
            assert data.get("status") == "ok"

            result = data.get("result", {})
            root_uri = result.get("root_uri")
            assert_root_uri_valid(root_uri)

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_source_format(api_client, root_uri, ["text", "markdown"])

            assert_resource_indexed(api_client, root_uri, unique_keyword)

            print(f" TC-B14 , root_uri: {root_uri}")
        finally:
            cleanup_temp_dir(temp_dir)
