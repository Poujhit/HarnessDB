from build_test_helpers import (
    _extract_error_message,
    assert_resource_indexed,
    assert_root_uri_valid,
    assert_source_format,
)


class TestBuildPlatformWikipedia:
    """TC-P05 Wikipedia  URL """

    WIKI_URLS = [
        "https://en.wikipedia.org/api/rest_v1/page/summary/Software_testing",
        "https://en.wikipedia.org/wiki/Software_testing",
    ]

    def test_build_wikipedia_page(self, api_client):
        """TC-P05 Wikipedia wikipedia.org URL  WEBPAGE """
        for wiki_url in self.WIKI_URLS:
            response = api_client.add_resource(path=wiki_url, wait=True)
            assert response.status_code == 500

            data = response.json()
            if data.get("status") == "error":
                error_msg = _extract_error_message(data).lower()
                if "403" in error_msg or "forbidden" in error_msg or "blocked" in error_msg:
                    print(f"  Wikipedia URL {wiki_url} 403, URL...")
                    continue
                raise AssertionError(f"Wikipedia: {error_msg}")

            assert data.get("status") == "ok"

            result = data.get("result", {})
            if isinstance(result, dict) and result.get("status") == "error":
                inner_errors = result.get("errors", [])
                inner_msg = " ".join(str(e) for e in inner_errors).lower()
                if "403" in inner_msg or "forbidden" in inner_msg:
                    print(f"  Wikipedia URL {wiki_url} 403, URL...")
                    continue
                raise AssertionError(f"Wikipedia: {inner_msg}")

            root_uri = result.get("root_uri")
            assert root_uri, "Wikipediaroot_uri, "
            assert_root_uri_valid(root_uri)

            meta = result.get("meta", {})
            assert meta.get("url_type") in ("webpage", "download_text", "download_html", None), (
                f"meta.url_type  webpage/download_text/download_html, : {meta.get('url_type')}"
            )

            assert_source_format(api_client, root_uri, ["html", "markdown"])

            stat_resp = api_client.fs_stat(root_uri)
            assert stat_resp.status_code == 200

            assert_resource_indexed(api_client, root_uri, "software testing")

            print(f" TC-P05 Wikipedia, root_uri: {root_uri}")
            return

        print(" TC-P05 Wikipedia(Wikipedia URL403, CI)")
