import json
import os
import tempfile


class TestAddResource:
    def test_add_resource_simple(self, api_client):
        try:
            print("\n" + "=" * 80)
            print(" 1: ")
            print("=" * 80)

            with tempfile.TemporaryDirectory() as temp_dir:
                test_file_path = os.path.join(temp_dir, "test_file.txt")
                test_content = " add_resource API\n"
                test_content += ""

                with open(test_file_path, "w", encoding="utf-8") as f:
                    f.write(test_content)

                print(f" : {test_file_path}")
                print(f" : {test_content}")

                print("\n" + "=" * 80)
                print(" 2:  add_resource API ")
                print("=" * 80)

                response = api_client.add_resource(
                    path=test_file_path, reason=" add_resource API ", wait=True
                )
                print(f"\nAdd resource API status code: {response.status_code}")

                data = response.json()
                print("\n" + "=" * 80)
                print("Add Resource API Response:")
                print("=" * 80)
                print(json.dumps(data, indent=2, ensure_ascii=False))
                print("=" * 80 + "\n")

                assert data.get("status") == "ok", f"Expected status 'ok', got {data.get('status')}"
                assert data.get("error") is None, (
                    f"Expected error to be null, got {data.get('error')}"
                )
                assert "result" in data, "'result' field should exist"

                result = data.get("result", {})
                assert "root_uri" in result, "Result should contain 'root_uri' field"

                imported_uri = result.get("root_uri")
                assert imported_uri is not None, "Imported URI should not be None"
                assert imported_uri.startswith("viking://"), (
                    f"URI should start with 'viking://', got {imported_uri}"
                )

                print(f" URI: {imported_uri}")

                print("\n" + "=" * 80)
                print(" 3: ")
                print("=" * 80)

                response = api_client.fs_ls(imported_uri)
                print(f"\nList imported file API status code: {response.status_code}")

                data = response.json()
                assert data.get("status") == "ok", f"Expected status 'ok', got {data.get('status')}"

                print(" ")
                print("\n" + "=" * 80)
                print(" ")
                print("=" * 80)

        except Exception as e:
            print(f"Error: {e}")
            raise
